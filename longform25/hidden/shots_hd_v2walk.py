"""Line-locked picture beats for "What If You Were the Strongest but Pretended to Be Weak?".
Beat = (stage, camera, size, action, dialogue). One painter per stage animates its people by time (nevermiss pattern).
Scale rule: the 30 m robot TITAN is only shown whole in far shots, where people are drawn at FAR scale (true scale);
close shots show only its fist / chest plate."""
import math
import random
import sys
from pathlib import Path

import cairo
from timeline import FPS

HERE = Path(__file__).resolve().parent
import hd_cast as HC
import hd_sets as S
import shots_nm as NM                                    # cast-independent helpers (crowds, text, phone)
import longform25.luck.lcast as LC
LC.HEIGHT.update(HC.NEW_H); LC.CAST.update(HC.NEW_CAST); LC.head_details = HC.head_details

import emotion as E
from hd_cast import A, I, K, PPM, HEIGHT, CAST, draw, heart_shape
import camera as CM
from sets_kit import box, oval, poly, line, label, halo, gradient
from longform25.assetlib import interact as IT
from longform25.assetlib.home import bed as BED, chair as CHAIR
from longform25.assetlib.vehicles import box_truck as TRUCK, city_bus as BUS, sedan as SEDAN, police_car as POLICE
from longform25.assetlib.animals import cat as CAT
import storyboard as SB

F = K.FLOOR
FPS = 30
LANG = {}
ROAD = S.ROAD
TRUCK_STOP = 430                       # truck x when stopped (front bumper ≈ 1374)
TRUCK_FRONT = TRUCK_STOP + 3.75 * PPM
FAR = .13                              # people scale in Titan far shots (true scale vs the 30 m robot)
NAVY = "2879dc"


# ------------------------------------------------------------------ registration
def beat(stage, x, y, z, act, size="full", dlg=False):
    return stage, (x, y, z), size, act, dlg


def register(r):
    def st(name, dsize="full"):
        return lambda x, y, z, a, s=dsize, d=False: beat(name, x, y, z, a, s, d)
    rain, day, city = st("street_rain", "wide"), st("street_day"), st("city_night", "wide")
    hal, gym, caf, kit, kn = st("hallway"), st("gym"), st("cafeteria"), st("kitchen"), st("kitchen_night")
    bed, bdn, news, mall, par = st("bedroom"), st("bedroom_night"), st("news"), st("mall", "wide"), st("parade", "wide")
    maya, lab, brg, std = st("maya_room"), st("lab"), st("bridge", "wide"), st("stadium", "wide")
    stn, vip, por = st("stands"), st("vip"), st("porch_day")
    cuts = [
        # c01 HOOK
        ("c01_r1", [rain(1100, 760, .86, "truck_slide", "wide"), rain(1520, 930, 1.7, "rosie_who", "medium", True)], [("who", .6)]),
        ("c01_n1", [rain(1200, 675, 1.0, "grille_ins", "close")], None),
        ("c01_tv", [hal(1780, 350, 3.1, "tv_mystery", "close")], None),
        ("c01_n2", [city(1200, 600, .9, "drones")], None),
        ("c01_t1", [gym(1350, 700, 1.25, "rope_fail", "full", True)], None),
        ("c01_n3", [gym(1250, 700, 1.15, "rope_slide"), gym(1200, 675, 1.0, "palm_ins", "close")], [("that same", .55)]),
        ("c01_n4", [day(1000, 820, .95, "bus_lift", "wide"), day(520, 960, 1.6, "kitten_out", "medium"),
                    gym(1250, 700, 1.4, "ben_dangle")], [("he's the", .3), ("and he pretends", .65)]),
        ("c01_m1", [kn(1280, 760, 1.7, "mom_grip", "medium", True)], None),
        ("c01_n5", [brg(1200, 640, .95, "car_falls_tease", "wide")], None),
        ("c01_y1", [maya(760, 720, 1.25, "maya_pin", "medium", True)], None),
        ("c01_n6", [std(1200, 560, .86, "titan_tease", "wide"), hal(1200, 675, 1.0, "page_tease", "close")], [("stay to", .55)]),
        # c02 THREE WEEKS EARLIER
        ("c02_n1", [bed(1150, 880, 1.8, "alarm"), bed(1560, 820, 2.6, "alarm_tap", "close")], [("he turns", .45)]),
        ("c02_n2", [bed(1200, 675, 1.0, "broken_clocks", "close"), kit(1650, 760, 1.5, "alarm_box", "medium")], [("mom buys", .5)]),
        ("c02_r1", [kit(1350, 780, 1.6, "jar_ask", "medium", True)], None),
        ("c02_n3", [kit(1250, 780, 1.6, "jar_strain", "medium")], None),
        ("c02_b1", [kit(1200, 760, 1.9, "too_tight", "medium", True)], None),
        ("c02_n4", [kit(1200, 675, 1.0, "jar_tap", "close"), kit(1350, 780, 1.6, "jar_open", "medium")], [("pop", .6, -.3)]),
        ("c02_r2", [kit(1500, 780, 1.8, "loosened", "medium", True)], None),
        ("c02_n5", [kit(1300, 760, 1.35, "house_dream"), kit(1180, 760, 2.4, "shh", "mcu")], [("and nobody", .6)]),
        ("c02_n6", [kit(1200, 675, 1.0, "heart_ins", "close"), kit(1300, 800, 1.6, "little_rosie", "medium")], [("rosie sewed", .3)]),
        ("c02_n7", [hal(1200, 720, 1.0, "school_wide", "wide"), hal(1150, 780, 1.35, "backpack")], [("ben carries", .3)]),
        ("c02_o1", [hal(1250, 780, 1.6, "omar_ok", "medium", True)], None),
        ("c02_b2", [hal(1150, 780, 1.8, "leg_day", "medium", True)], None),
        ("c02_n8", [hal(1000, 760, 1.3, "door_fail")], None),
        ("c02_c1", [gym(1450, 760, 1.5, "coach_rope", "medium", True)], None),
        ("c02_n9", [gym(1250, 640, 1.1, "rope_climb"), gym(1250, 700, 1.15, "class_laughs"), gym(1200, 300, 2.2, "hook_bent", "close")],
         [("everyone", .5), ("nobody", .75)]),
        ("c02_t1", [caf(1400, 760, 1.45, "tyler_calls", "medium", True)], None),
        ("c02_n10", [caf(1640, 820, 1.35, "tyler_wins"), caf(1640, 860, 1.6, "ben_sits_down", "medium")], [("losing", .45)]),
        ("c02_n11", [caf(1640, 860, 1.7, "wrestle_soft", "medium"), caf(1640, 860, 1.7, "wrestle_hard", "medium"),
                     caf(1640, 860, 1.7, "wrestle_lose", "medium")], [("push too much", .35), ("ben loses", .7)]),
        ("c02_n12", [caf(1200, 675, 1.0, "dent_ins", "close"), caf(1200, 675, 1.0, "tray_cover", "close")], [("ben puts", .5)]),
        ("c02_n13", [caf(1100, 760, 1.3, "maya_writes"), caf(950, 820, 2.0, "maya_close", "medium"), caf(1450, 780, 2.0, "ben_looks", "medium")],
         [("she runs", .3), ("ben has", .7)]),
        # c03 THE TRUCK
        ("c03_n1", [rain(1200, 700, .9, "rain_wide", "wide")], None),
        ("c03_n2", [rain(1350, 800, 1.3, "rosie_cross"), rain(800, 760, 1.0, "truck_brakes", "wide")], [("a delivery", .4)]),
        ("c03_n3", [rain(2000, 800, 1.6, "ben_busstop", "medium"), rain(1500, 760, 1.0, "blur", "wide")], [("half a second", .5)]),
        ("c03_n4", [rain(1350, 800, 1.5, "ben_stops"), rain(1340, 960, 2.2, "hand_truck", "close")], [("twenty tons", .4)]),
        ("c03_n5", [rain(1100, 760, .95, "ben_back", "wide"), rain(2020, 800, 1.9, "hand_shake", "medium")], [("hood up", .6)]),
        ("c03_r1", [rain(1520, 930, 1.7, "rosie_who", "medium", True)], None),
        ("c03_n6", [hal(1200, 675, 1.0, "phone_views", "close"), hal(1200, 720, 1.0, "hall_phones", "wide")], [("rain", .5)]),
        ("c03_tv", [news(1200, 640, 1.2, "anchor_hoodie", "full", True)], None),
        ("c03_n7", [hal(1200, 720, 1.0, "hoodies", "wide"), hal(1200, 780, 1.7, "raincoat", "medium")], [("mom makes", .5)]),
        ("c03_k1", [news(1200, 680, 1.4, "kane_tv", "medium", True)], None),
        ("c03_n8", [lab(1200, 640, .95, "drone_factory", "wide"), city(1200, 600, .9, "drones")], [("that night", .35)]),
        ("c03_n9", [city(1300, 520, 1.6, "drone_close", "medium")], None),
        # c04 MAYA HIRES HIM
        ("c04_y1", [hal(1300, 780, 1.6, "maya_hire", "medium", True)], None),
        ("c04_b1", [hal(1450, 780, 1.9, "ben_me", "medium", True)], None),
        ("c04_y2", [hal(1250, 780, 1.8, "maya_perfect", "medium", True)], None),
        ("c04_n1", [hal(1300, 760, 1.3, "hired")], None),
        ("c04_n2", [day(1300, 820, 1.25, "measure"), day(1200, 675, 1.0, "grille_tape", "close")], [("ben stands", .45)]),
        ("c04_y3", [day(1450, 880, 1.8, "maya_monster", "medium", True)], None),
        ("c04_b2", [day(1600, 880, 1.8, "ben_grandma", "medium", True)], None),
        ("c04_n3", [day(1520, 880, 1.6, "maya_laughs", "medium")], None),
        ("c04_n4", [mall(1200, 560, .86, "mall_wide", "wide"), mall(1200, 600, 1.05, "elevator_fall"), mall(1200, 760, 1.15, "elevator_held", "medium")],
         [("a mall", .2), ("it stops", .65)]),
        ("c04_n5", [par(1100, 620, .9, "beam_drop", "wide"), par(1500, 700, 1.3, "beam_river")], [("the beam", .5)]),
        ("c04_n6", [caf(1300, 760, 1.25, "bathroom")], None),
        ("c04_o1", [caf(1200, 800, 1.7, "omar_doctor", "medium", True)], None),
        ("c04_n7", [news(1200, 640, 1.0, "reward", "wide"), city(1200, 700, 1.0, "drones_low")], [("kane's", .6)]),
        ("c04_n8", [par(1200, 860, 1.4, "maya_mud"), par(1200, 675, 1.0, "patch_ins", "close")], [("with a tiny", .55)]),
        ("c04_n9", [maya(760, 720, 1.2, "maya_pin2")], None),
        # c05 THE TURN
        ("c05_t1", [news(1250, 640, 1.2, "tyler_tv", "medium", True)], None),
        ("c05_n1", [news(1200, 680, 1.1, "tyler_fame"), day(1300, 780, 1.1, "black_car")], [("then he gets", .5)]),
        ("c05_n2", [lab(1200, 700, 1.1, "tyler_machine")], None),
        ("c05_k1", [lab(1350, 760, 1.6, "kane_real", "medium", True)], None),
        ("c05_n3", [day(1500, 780, 1.3, "flyers"), day(1200, 675, 1.0, "flyer_ins", "close")], [("his mom", .35)]),
        ("c05_n4", [day(1450, 780, 1.2, "ben_passes")], None),
        ("c05_n5", [gym(1150, 470, 1.0, "omar_hook"), caf(1450, 860, 1.8, "omar_dent", "medium"), hal(1300, 780, 1.4, "omar_finds")],
         [("then the dented", .3), ("then he finds", .65)]),
        ("c05_o1", [hal(1150, 780, 1.8, "omar_trust", "medium", True)], None),
        ("c05_b1", [hal(1450, 780, 1.9, "nothing_tell", "medium", True)], None),
        ("c05_n6", [caf(1300, 780, 1.4, "no_seat")], None),
        ("c05_n7", [hal(1300, 780, 1.6, "maya_sleeve", "medium"), hal(1200, 675, 1.0, "hole_ins", "close"), hal(1250, 760, 1.2, "maya_leaves")],
         [("she doesn't", .45), ("she stops", .7)]),
        # c06 THE PAST
        ("c06_n1", [bdn(1100, 700, 1.2, "drone_window"), bdn(900, 700, 1.5, "curtains", "medium")], [("mom pulls", .65)]),
        ("c06_m1", [kn(1280, 760, 1.7, "mom_grip2", "medium", True)], None),
        ("c06_b1", [kn(1400, 760, 1.9, "ben_upset", "medium", True)], None),
        ("c06_m2", [kn(1200, 760, 1.9, "remember", "medium", True)], None),
        ("c06_n2", [brg(1200, 600, .9, "car_falls", "wide")], None),
        ("c06_n3", [brg(1200, 700, 1.15, "kid_pulls")], None),
        ("c06_n4", [por(1300, 760, 1.2, "suits_door"), por(1650, 860, 1.6, "cage", "medium")], [("and a cage", .7, -.3)]),
        ("c06_n5", [rain(1100, 700, .95, "drive_away", "wide"), rain(1200, 640, 1.2, "new_names")], [("new town", .5)]),
        ("c06_n6", [por(1200, 675, 1.0, "k_pin_old", "close"), news(1200, 675, 1.0, "k_pin_now", "close")], [("a letter", .55)]),
        ("c06_n7", [bdn(1200, 760, 1.4, "birthday"), bdn(1200, 675, 1.0, "calendar_ins", "close")], [("nobody", .45)]),
        ("c06_tv", [news(1200, 640, 1.1, "titan_news", "full", True)], None),
        # c07 CLIMAX
        ("c07_n1", [std(1200, 560, .86, "stadium_wide", "wide"), std(1350, 860, 1.5, "band_rosie", "medium"), std(950, 860, 1.6, "maya_field", "medium")],
         [("rosie plays", .3), ("maya is", .65)]),
        ("c07_n2", [std(1200, 560, .86, "titan_walks", "wide"), std(1450, 640, 1.2, "pod_tyler", "medium")], [("and in the glass", .5)]),
        ("c07_k1", [vip(1150, 700, 1.5, "kane_mic", "medium", True)], None),
        ("c07_n3", [std(1200, 560, .86, "titan_red", "wide"), std(1100, 560, .9, "goalpost"), std(1300, 560, .9, "toward_band")],
         [("it rips", .3), ("and it walks", .68)]),
        ("c07_n4", [stn(1200, 500, 1.6, "top_row", "medium"), stn(1250, 520, 2.4, "wrist_go", "mcu")], [("mom grabs", .45)]),
        ("c07_m1", [stn(1150, 520, 2.2, "mom_go", "mcu", True)], None),
        ("c07_n5", [stn(1250, 520, 1.8, "coat_off", "medium"), stn(1200, 675, 1.0, "hole_ins2", "close")], [("with a hole", .55)]),
        ("c07_n6", [stn(1250, 470, 2.6, "hood_down", "mcu"), std(1200, 560, .9, "crowd_sees", "wide")], [("he pulls", .55)]),
        ("c07_n7", [stn(1300, 560, 1.15, "jump_air"), std(1200, 900, 1.4, "land_crack")], [("and lands", .45)]),
        ("c07_n8", [std(1200, 560, .86, "titan_swing", "wide"), std(1200, 760, 1.2, "catch_fist"), std(1200, 560, .9, "crowd_frozen", "wide")],
         [("ben catches", .25), ("forty thousand", .7)]),
        ("c07_n9", [std(1150, 700, 1.15, "pod_open")], None),
        ("c07_t1", [std(1150, 680, 1.3, "tyler_you", "medium", True)], None),
        ("c07_b1", [std(1100, 680, 1.3, "sorry_long", "medium", True)], None),
        ("c07_n10", [std(1150, 700, 1.15, "arm_cube"), std(1200, 560, .86, "titan_sits", "wide")], [("and the robot", .45)]),
        ("c07_n11", [vip(1150, 700, 1.5, "kane_smile", "medium")], None),
        ("c07_k2", [vip(1100, 720, 2.2, "got_you", "mcu", True)], None),
        ("c07_n12", [std(1000, 860, 1.5, "maya_cam", "medium"), std(1200, 820, 1.2, "omar_runs")], [("and omar", .45)]),
        ("c07_n13", [std(1200, 300, 1.6, "big_screen", "medium"), vip(1150, 700, 1.5, "kane_caught", "medium")], [("press the", .6)]),
        ("c07_n14", [vip(1200, 700, 1.25, "arrest")], None),
        # c08 RESOLUTION + MIRROR
        ("c08_n1", [hal(1200, 675, 1.0, "front_page", "close"), hal(1200, 720, 1.0, "paper_read", "wide")], [("four words", .45)]),
        ("c08_y1", [hal(1250, 780, 1.8, "maya_assist", "medium", True)], None),
        ("c08_b1", [hal(1400, 780, 1.9, "still_am", "medium", True)], None),
        ("c08_n2", [por(1250, 800, 1.4, "cousins")], None),
        ("c08_n3", [caf(1300, 780, 1.4, "omar_seat")], None),
        ("c08_n4", [por(1250, 760, 1.2, "barbecue"), bed(1560, 820, 2.6, "one_clock", "close")], [("mom buys", .55)]),
        ("c08_n5", [kit(1200, 675, 1.0, "sew_new", "close"), kit(1300, 780, 1.6, "rosie_sews", "medium")], [("bigger", .5)]),
        ("c08_r1", [kit(1450, 780, 1.6, "jar_ask2", "medium", True)], None),
        ("c08_n6", [kit(1250, 780, 1.6, "two_fingers", "medium"), kit(1300, 760, 1.25, "eye_roll")], [("rosie rolls", .6)]),
        ("c08_n7", [kit(1300, 740, 1.1, "end_wide", "wide")], None),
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


def eout(x):
    x = I.clamp(x)
    return 1 - (1 - x) ** 3


def seg(p, a, b):
    return I.clamp((p - a) / max(b - a, 1e-6))


def mouth_of(k, who):
    from hdcore import speaking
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


import json as _json
_ORDER = [l["id"] for l in _json.loads((HERE / "out" / "global.json").read_text())["lines"]]


def heart_state(k, scale=1):
    if scale < .8:
        return None                                       # little Ben (flashbacks): Rosie hasn't sewn it yet
    lid = k.shot.line["id"]
    i = _ORDER.index(lid)
    if lid == "c01_m1" or _ORDER.index("c04_n8") <= i < _ORDER.index("c08_n5"):
        return "hole"
    if i >= _ORDER.index("c08_n5"):
        return "new"
    return "patch"


def act(k, who, x, floor, pose, scale=1, heart="patch", shadow=True, key=None):
    if who == "BEN":
        heart = heart_state(k, scale)
    rig = draw(k.c, who, x, floor, finish(k, who, pose), scale=scale, shadow=shadow, heart=heart)
    k.rigs[key or who] = rig
    return rig


def idle(k, d, emo="neutral", **over):
    s = math.sin(k.t * 1.7 + d)
    base = A.merge(A.offer(d), emo=emo, reach={}, mouth=0, lean=.012 * s * d)
    base["bob"] = -1.5 * abs(math.sin(k.t * 1.1))
    return A.merge(base, **over)


def talk(k, d, emo="smile", energy=.5, **over):
    return A.merge(A.talk(k.t, d, energy), emo=emo, **over)


def walking(k, d, speed=.9, emo="neutral", **over):
    return A.merge(I.walk(k.t, speed, facing=d), emo=emo, **over)


def walk_dx(t, u, h, speed=.9, d=1, run=False):
    """Foot-locked distance walked since the shot started (signed by facing)."""
    g = I.run if run else I.walk
    return h * (g(t, speed, facing=d)["travel"] - g(t - u, speed, facing=d)["travel"])


def kdx(k, who, speed=.9, d=1, run=False, scale=1.):
    return walk_dx(k.t, k.u, HEIGHT[who] * scale, speed, d, run)


def running(k, d, speed=1., emo="neutral", **over):
    return A.merge(I.run(k.t, speed, facing=d), emo=emo, **over)


def sit_chair(k, who, x, d, pose):
    SB.sit(CHAIR, k.c, x, who, d, pose=finish(k, who, pose))
    h = HEIGHT[who]
    k.rigs[who] = {"head": (x + d * .05 * h, F - .74 * h, .15 * h), "hands": {}}


def extra(k, name, col, x, floor, pose, scale=1, hair=None, head=None, h=440):
    ch = I.Ch(name, col, hair=hair, head=head or "1b1820")
    return I.draw_char(k.c, ch, x, floor, h * scale, finish(k, name, pose), .24)


STUDENTS = (("b96554", "curly"), ("688958", "long"), ("bd8a42", None), ("8a7fb0", "braids"), ("c9c2b8", "cap"),
            ("795861", "long"), ("d27a5e", None), ("5d7aa8", "beanie"))


def students(k, xs, floor=F, emo="neutral", look=None, mood="idle", scale=1., seed=0, blue=False):
    rnd = random.Random(seed)
    for j, x in enumerate(xs):
        col, hair = STUDENTS[(j + seed) % len(STUDENTS)]
        if blue:
            col = ("2879dc", "2f6fc4", "3a86e0")[j % 3]
            hair = ("cap", "beanie", "long", "braids")[j % 4]
        d = 1 if (look if look is not None else (1200 - x)) > 0 else -1
        hh = rnd.choice((410, 425, 440, 455))
        if mood == "laugh":
            pose = A.merge(I.laugh_bounce(k.t + j * .3), look=(.6 * d, 0))
        elif mood == "walk":
            pose = walking(k, d, .8)
            x = (x + walk_dx(k.t, k.u, hh * scale * .9, .8, d) + 300) % 3000 - 300
            extra(k, f"S{j}", col, x, floor - 45 * scale, pose, hair=hair, h=hh * .9, scale=scale)   # back lane
            continue
        elif mood == "shock":
            pose = A.merge(A.hands_on_head(k.t + j, d, "shock"), look=(.7 * d, -.2))
        else:
            pose = idle(k, d, emo, look=(.7 * d, -.1))
        extra(k, f"S{j}", col, x, floor, pose, hair=hair, h=hh, scale=scale)


def rain_fx(k, a=1., bounds=(0, 0, 2400, 1350)):
    rnd = random.Random(int(k.t * 20))
    c = k.c
    c.save()
    for _ in range(int(260 * a)):
        x, y = rnd.uniform(bounds[0], bounds[2]), rnd.uniform(bounds[1], bounds[3])
        ln = rnd.uniform(20, 48)
        c.move_to(x, y); c.line_to(x - 8, y + ln)
        c.set_source_rgba(.82, .85, .95, rnd.uniform(.18, .45)); c.set_line_width(rnd.uniform(1.4, 2.6)); c.stroke()
    c.restore()


def streak(k, x0, x1, y, a, col=NAVY):
    """Blue motion blur of Ben moving faster than the eye."""
    if a <= 0:
        return
    c = k.c
    for j in range(7):
        yy = y - 360 + j * 60
        g = cairo.LinearGradient(x0, yy, x1, yy)
        g.add_color_stop_rgba(0, *I.C(col), 0); g.add_color_stop_rgba(1, *I.C(col), .55 * a)
        c.set_source(g); c.set_line_width(22 - abs(j - 3) * 4); c.move_to(x0, yy); c.line_to(x1, yy); c.stroke()


def headphones(c, rig):
    hx, hy, r = rig["head"]
    c.save(); c.new_path(); c.arc(hx, hy, r * 1.08, math.pi * 1.05, math.pi * 1.95)
    c.set_source_rgb(*I.C("f4f2f4")); c.set_line_width(r * .14); c.stroke(); c.restore()
    for s in (-1, 1):
        box(c, hx + s * r * 1.0 - r * .18, hy - r * .25, r * .36, r * .5, "ee7fb0", r * .12)


def truck(k, x, d=1, dip=0., smoke=0., roll=0., view="side"):
    TRUCK.draw(k.c, x, ROAD, PPM, d, dict(view=view, wheel_angle=roll, brake_dip=dip, smoke=smoke, driver=False))


def handprint(c, x, y, s=1., col="5b6270", hi="e6eaf0"):
    """Flat recessed hand dent: light rim offset down-right, then a slightly darker sunken hand (one connected shape)."""
    c.save(); c.translate(x, y); c.scale(s, s)

    def shape(dx, dy, col):
        def put():
            c.set_source_rgb(*I.C(col)); c.fill()
        I.rrect(c, -48 + dx, -40 + dy, 96, 100, 30); put()
        for fx, ln in ((-36, 70), (-12, 84), (12, 80), (35, 64)):
            I.rrect(c, fx - 11 + dx, -40 - ln + dy, 22, ln + 20, 11); put()
        c.save(); c.translate(52 + dx, 6 + dy); c.rotate(.75)
        I.rrect(c, -12, -50, 24, 62, 12); put()
        c.restore()
    shape(-4, -4, "2a2d35")                                           # shadow on the upper-left inner edge
    shape(3, 3, hi)                                                   # lit lower-right inner edge
    shape(0, 0, col)
    c.restore()


def dent_front(c):
    """Side view: hand dent on the orange cab corner, just above the bumper."""
    handprint(c, TRUCK_FRONT - 26, ROAD - 300, .42, "c9621f", "f4a36a")


def grille(c, x, y, w, h, dent=True, wet=True, burst=False):
    box(c, x - 600, y - 400, w + 1200, h + 800, "e8792e", 0)
    for sx in (-1, 1):
        oval(c, x + w / 2 + sx * (w / 2 + 230), y + h * .35, 120, 90, "fff3c4")
        oval(c, x + w / 2 + sx * (w / 2 + 230), y + h * .35, 90, 66, "fffbe8")
    box(c, x - 500, y + h + 40, w + 1000, 120, "9aa1ae", 20)
    box(c, x - 20, y - 20, w + 40, h + 40, "c9ced8", 18)
    box(c, x, y, w, h, "3a3f4a", 10)
    for j in range(9):
        box(c, x + 10, y + 12 + j * (h - 20) / 9, w - 20, (h - 20) / 9 * .55, "dfe3ea", 4)
    if dent:
        handprint(c, x + w * .52, y + h * .62, 2.3, "8d95a4", "f4f6f9")
        for j in range(10 if burst else 0):
            a = j / 10 * math.tau
            line(c, ((x + w * .52 + 130 * math.cos(a), y + h * .55 + 130 * math.sin(a)),
                     (x + w * .52 + 190 * math.cos(a), y + h * .55 + 190 * math.sin(a))), "9aa1ae", 3)
    if wet:
        rnd = random.Random(2)
        for _ in range(40):
            xx, yy = rnd.uniform(x, x + w), rnd.uniform(y, y + h)
            oval(c, xx, yy, 4, 6, "e8eefc")


def jar(c, x, y, s=1., open_=0., lid_at=None):
    box(c, x - 46 * s, y - 120 * s, 92 * s, 120 * s, "cfe8d6", 14 * s)
    for j in range(5):
        oval(c, x - 22 * s + (j % 2) * 40 * s, y - 30 * s - j * 18 * s, 16 * s, 9 * s, "6f9a3c")
    if open_ >= 1 and lid_at:
        box(c, lid_at[0] - 50 * s, lid_at[1] - 18 * s, 100 * s, 26 * s, "c9483f", 6 * s)
    elif open_ < 1:
        box(c, x - 50 * s, y - 138 * s - open_ * 20 * s, 100 * s, 26 * s, "c9483f", 6 * s)


def tv_screen(c, x, y, w, h, kind, t):
    box(c, x - 12, y - 12, w + 24, h + 24, "1a1a20", 10)
    box(c, x, y, w, h, "1d2b55", 4)
    cx = x + w / 2
    if kind == "mystery":
        box(c, x, y, w, h * .2, "c63c3c", 0)
        label(c, "BREAKING", x + w * .2, y + h * .1, int(h * .1), "ffffff")
        blurry_hoodie(c, x + w * .25, y + h * .58, h * .42)
        label(c, "MYSTERY HERO", x + w * .68, y + h * .42, int(h * .1), "ffffff")
        label(c, "$1,000,000", x + w * .68, y + h * .6, int(h * .14), "ffd257")
        label(c, "FOR A NAME", x + w * .68, y + h * .77, int(h * .08), "cfe0ff")
    elif kind == "hoodie":
        blurry_hoodie(c, x + w * .2, y + h * .6, h * .55)
        box(c, x, y, w, h * .2, "c63c3c", 0)
        label(c, "WHO IS THE HOODIE?", cx, y + h * .1, int(h * .1), "ffffff")
    elif kind == "titan":
        robot_silhouette(c, cx, y + h * .85, h * .7, "c63c3c")
        box(c, x, y, w, h * .18, "c63c3c", 0)
        label(c, "TITAN  •  SATURDAY  •  LIVE", cx, y + h * .09, int(h * .08), "ffffff")
    elif kind == "kane":
        box(c, x, y, w, h * .18, "24252b", 0)
        label(c, "KANE ROBOTICS", cx, y + h * .09, int(h * .09), "ffffff")
        label(c, "$1,000,000", x + w * .22, y + h * .5, int(h * .14), "ffd257")
        label(c, "REWARD", x + w * .22, y + h * .68, int(h * .08), "cfe0ff")
    elif kind == "tyler":
        box(c, x, y, w, h * .2, "c63c3c", 0)
        label(c, "\"I'M THE HOODIE\"", cx, y + h * .1, int(h * .1), "ffffff")
        blurry_hoodie(c, x + w * .2, y + h * .6, h * .45)
    elif kind == "school":
        box(c, x, y, w, h, "2a5d9c", 4)
        label(c, "GO HAWKS!", cx, y + h * .35, int(h * .16), "ffd257")
        label(c, "HOMECOMING IN 3 WEEKS", cx, y + h * .65, int(h * .09), "ffffff")
    elif kind == "paper":
        box(c, x, y, w, h, "2a5d9c", 4)
        label(c, "HIS NAME IS BEN", cx, y + h * .45, int(h * .13), "ffffff")
    elif kind.startswith("reward"):
        n = kind.split(":")[1]
        box(c, x, y, w, h * .18, "24252b", 0)
        label(c, "REWARD FOR THE HOODIE", cx, y + h * .09, int(h * .08), "ffffff")
        label(c, n, cx, y + h * .55, int(h * .22), "ffd257")


def blurry_hoodie(c, x, y, h):
    """Grainy phone still of a figure in a raised blue hood, face in shadow — layered offsets read as motion blur."""
    for j, al in ((2, .25), (1, .45), (0, 1.)):
        dx = j * h * .06
        c.save(); c.translate(x + dx, y); c.push_group()
        c.move_to(-h * .34, h * .46); c.curve_to(-h * .36, h * .05, -h * .22, -h * .05, 0, -h * .06)
        c.curve_to(h * .22, -h * .05, h * .36, h * .05, h * .34, h * .46); c.close_path()
        c.set_source_rgb(*I.C(NAVY)); c.fill()
        c.new_path(); c.arc(0, -h * .2, h * .2, 0, math.tau); c.set_source_rgb(*I.C("2a6fc8")); c.fill()
        c.new_path(); c.arc(0, -h * .17, h * .125, 0, math.tau); c.set_source_rgb(*I.C("0c1020")); c.fill()
        c.pop_group_to_source(); c.paint_with_alpha(al); c.restore()


def robot_silhouette(c, x, y, h, eye="c63c3c"):
    s = h / 1000
    box(c, x - 150 * s, y - 1000 * s, 300 * s, 230 * s, "4a5160", 40 * s)
    for ex in (-60, 60):
        oval(c, x + ex * s, y - 890 * s, 26 * s, 20 * s, eye)
    box(c, x - 260 * s, y - 760 * s, 520 * s, 420 * s, "5a6273", 50 * s)
    for sx in (-1, 1):
        box(c, x + sx * 320 * s - 60 * s, y - 740 * s, 120 * s, 420 * s, "4a5160", 40 * s)
        box(c, x + sx * 120 * s - 70 * s, y - 340 * s, 140 * s, 340 * s, "4a5160", 30 * s)


# ------------------------------------------------------------------ TITAN (true scale: 30 m)
def titan(k, x, floor, s, *, eyes="5ad1ff", step=0., arm_cube=False, sit=0., pod_tyler=True, post=False,
          fist_to=None, reach=0., crouch=0.):
    """30 m robot. fist_to/reach: its left fist travels to a world point (a punch); sit 0..1 lowers it onto the grass."""
    c = k.c
    H_ = 30 * PPM * s
    u = H_ / 1000
    y = floor
    bob = math.sin(step * math.pi * 2) * 8 * u
    drop = max(sit * 300, crouch * 160) * u
    ty = y - 400 * u + bob + drop
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sx, ph in ((-1, 0), (1, math.pi)):
        hip = (x + sx * 110 * u, ty)
        if sit > 0 or crouch > 0:
            bend = max(sit, crouch)
            knee = (x + sx * (110 + 170 * bend) * u, ty - 120 * u * sit + (y - ty) * .45 * (1 - sit))
            foot = (x + sx * (150 + 260 * sit) * u, y - 30 * u)
            line(c, (hip, knee), "4a5160", 150 * u); line(c, (knee, foot), "4a5160", 130 * u)
            oval(c, knee[0], knee[1], 70 * u, 70 * u, "3a404d")
            box(c, foot[0] - 95 * u, y - 70 * u, 190 * u, 70 * u, "3a404d", 20 * u)
        else:
            lift = max(0, math.sin(step * math.pi * 2 + ph)) * 40 * u
            box(c, hip[0] - 70 * u, ty - lift, 140 * u, y - ty, "4a5160", 30 * u)
            oval(c, hip[0], ty + (y - ty) * .5 - lift, 72 * u, 60 * u, "3a404d")
            box(c, hip[0] - 95 * u, y - 70 * u - lift, 190 * u, 70 * u, "3a404d", 20 * u)
    box(c, x - 240 * u, ty - 420 * u, 480 * u, 440 * u, "5a6273", 60 * u)                 # torso
    box(c, x - 240 * u, ty - 60 * u, 480 * u, 60 * u, "4a5160", 20 * u)
    for j in range(5):
        oval(c, x - 180 * u + j * 90 * u, ty - 30 * u, 9 * u, 9 * u, "2a2d35")
    box(c, x - 200 * u, ty - 380 * u, 400 * u, 40 * u, "e3a92e", 14 * u)
    label(c, "TITAN", x, ty - 358 * u, int(30 * u), "2a2d35")
    oval(c, x, ty - 210 * u, 96 * u, 96 * u, "3a404d")                                    # glass pod on the chest
    oval(c, x, ty - 210 * u, 82 * u, 82 * u, "cfe6f2")
    if pod_tyler:
        draw(c, "TYLER", x, ty - 150 * u, A.merge(A.plead(k.t, 1), emo="scared"), scale=s * .75, shadow=False)
    c.set_source_rgba(1, 1, 1, .2); c.arc(x, ty - 210 * u, 82 * u, 0, math.tau); c.fill()
    box(c, x - 60 * u, ty - 470 * u, 120 * u, 60 * u, "4a5160", 10 * u)                    # neck
    box(c, x - 130 * u, ty - 640 * u, 260 * u, 190 * u, "5a6273", 40 * u)                   # head
    box(c, x - 100 * u, ty - 580 * u, 200 * u, 50 * u, "1f2430", 20 * u)                    # visor
    for ex in (-50, 50):
        oval(c, x + ex * u, ty - 555 * u, 24 * u, 16 * u, eyes)
        if eyes == "ff3b3b":
            halo(c, x + ex * u, ty - 555 * u, 70 * u, 50 * u, "ff3b3b", .5)
    fist = None
    for sx in (-1, 1):
        sh = (x + sx * 290 * u, ty - 370 * u)
        oval(c, sh[0], sh[1], 80 * u, 80 * u, "4a5160")                                       # shoulder ball
        if sx == -1 and arm_cube:
            box(c, sh[0] - 110 * u, sh[1] - 40 * u, 170 * u, 170 * u, "6a7284", 16 * u)
            line(c, ((sh[0] - 110 * u, sh[1] + 45 * u), (sh[0] + 60 * u, sh[1] + 45 * u)), "3a404d", max(2, 6 * u))
            continue
        if sx == 1 and post:                                                                  # right arm raised, holding the goalpost
            end = (sh[0] + 280 * u, sh[1] - 330 * u)
            elbow = (sh[0] + 220 * u, sh[1] - 60 * u)
        else:
            rest = (sh[0] + sx * 60 * u, sh[1] + 420 * u)
            end = rest
            if sx == -1 and fist_to is not None:
                q = I.clamp(reach)
                end = (rest[0] + (fist_to[0] - rest[0]) * q, rest[1] + (fist_to[1] - rest[1]) * q)
            mx, my = (sh[0] + end[0]) / 2, (sh[1] + end[1]) / 2
            elbow = (mx + sx * 80 * u, my)
        line(c, (sh, elbow), "4a5160", 110 * u); line(c, (elbow, end), "4a5160", 100 * u)
        oval(c, elbow[0], elbow[1], 60 * u, 60 * u, "3a404d")
        oval(c, end[0], end[1], 75 * u, 66 * u, "3a404d")
        if sx == 1 and post:
            px, py = end
            line(c, ((px, py + 40 * u), (px, py - 260 * u)), "f2d23c", max(3, 26 * u))
            line(c, ((px - 200 * u, py - 260 * u), (px + 200 * u, py - 260 * u)), "f2d23c", max(3, 26 * u))
            for qx in (-200, 200):
                line(c, ((px + qx * u, py - 260 * u), (px + qx * u, py - 640 * u)), "f2d23c", max(3, 26 * u))
            oval(c, px, py + 60 * u, 40 * u, 30 * u, "6f5a40")                              # clump of turf on the base
        if sx == -1:
            fist = end
    return dict(pod=(x, ty - 210 * u), fist=fist, head=(x, ty - 555 * u))


def goalpost(c, x, floor, s, gone=False):
    if gone:
        poly(c, ((x - 60 * s, floor), (x + 60 * s, floor), (x + 30 * s, floor - 20 * s), (x - 40 * s, floor - 14 * s)), "7a5a3a")
        return
    h = 10 * PPM * s
    line(c, ((x, floor), (x, floor - h * .3)), "f2d23c", max(3, 30 * s))
    line(c, ((x - h * .28, floor - h * .3), (x + h * .28, floor - h * .3)), "f2d23c", max(3, 30 * s))
    for sx in (-1, 1):
        line(c, ((x + sx * h * .28, floor - h * .3), (x + sx * h * .28, floor - h)), "f2d23c", max(3, 30 * s))


def far_people(k, s=FAR, band=True, seed=3, mood="idle"):
    """Tiny band + players on the field for far shots (true scale)."""
    rnd = random.Random(seed)
    if band:
        for j in range(14):
            x = 1500 + (j % 7) * 55; y = 1040 + (j // 7) * 50
            extra(k, f"B{j}", "c63c3c" if j != 3 else "ee7fb0", x, y, idle(k, -1, "shock" if mood == "shock" else "smile"),
                  hair=None, scale=s / .35 * .35, h=440 * 1.0 * s / .16 * .16)
    return rnd


# ------------------------------------------------------------------ painters
def street(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    wet = k.shot.stage == "street_rain"
    if a in ("truck_slide", "rosie_cross", "truck_brakes"):
        stop = a == "truck_slide"
        q = eout(seg(p, 0, .82)) if stop else seg(p, 0, 1) * .55 + (.35 if a == "truck_brakes" else 0)
        x = -1900 + (TRUCK_STOP + 1900) * q
        rx = 1640 - 60 * seg(p, 0, .5)
        rig = act(k, "ROSIE", rx, ROAD, walking(k, -1, .7, "neutral") if p < .55 or not stop else A.merge(A.cower(t, -1), emo="scared"))
        headphones(c, rig)
        truck(k, x, 1, dip=.8 if q < .98 else .2, smoke=.9 if q < .98 else .2, roll=0 if q > .3 else t * 3)
        if stop:
            streak(k, 2080, TRUCK_FRONT + 40, ROAD - 40, seg(p, .66, .76) * (1 - seg(p, .8, .9)))
            if .78 < p < .9:
                SB.impact(c, TRUCK_FRONT + 10, ROAD - 420, 90, "ffffff")
        rain_fx(k)
    elif a in ("rosie_who",):
        truck(k, TRUCK_STOP, 1)
        dent_front(c)
        rig = act(k, "ROSIE", 1640, ROAD, A.merge(A.kneel(-1, "shock"), look=(-.9, -.3)))
        headphones(c, rig)
        rain_fx(k)
    elif a in ("grille_ins", "grille_ins2", "grille_tape"):
        gradient(c, 0, 0, 2400, 1350, "232a46" if wet else "6d7486", "141a30" if wet else "4a5060")
        grille(c, 750, 250, 900, 860, dent=True, wet=wet, burst=a == "grille_ins")
        if a == "grille_tape":
            line(c, ((900, 980), (1700, 980)), "f2d23c", 26)
            for j in range(19):
                line(c, ((910 + j * 42, 968), (910 + j * 42, 992)), "2a2d35", 3)
            box(c, 1660, 940, 110, 90, "f2d23c", 12)
        if wet:
            rain_fx(k)
    elif a == "rain_wide":
        truck(k, -1500 + 300 * p, 1, roll=t * 3)
        rig = act(k, "ROSIE", 1700 - 60 * p, ROAD, walking(k, -1, .7))
        headphones(c, rig)
        act(k, "BEN", 2080, F, A.merge(idle(k, -1, "neutral"), look=(-.8, -.1), hood=True))
        rain_fx(k)
    elif a == "ben_busstop":
        act(k, "BEN", 2080, F, A.merge(idle(k, -1, "shock"), look=(-.9, -.1), hood=True))
        rain_fx(k)
    elif a == "blur":
        truck(k, TRUCK_STOP - 300 + 300 * eout(p), 1, dip=.9, smoke=.9)
        rig = act(k, "ROSIE", 1640, ROAD, A.merge(A.cower(t, -1), emo="scared"))
        headphones(c, rig)
        streak(k, 2080, 1400, ROAD - 40, seg(p, .2, .45) * (1 - seg(p, .7, .9)))
        rain_fx(k)
    elif a in ("ben_stops", "hand_truck"):
        q = eout(seg(p, 0, .35))
        truck(k, TRUCK_STOP - 160 + 160 * q, 1, dip=.9 * (1 - q), smoke=.8 * (1 - q))
        bx = TRUCK_FRONT + 70
        rig = act(k, "BEN", bx, ROAD, A.merge(idle(k, -1, "angry"), look=(-.9, -.2), lean=-.08,
                                                 reach={"r": (-.36, -.62), "l": (.12, -.40)}, hood=True))
        if p < .45:
            SB.impact(c, TRUCK_FRONT, ROAD - 300, 70 + 40 * p, "ffffff")
        rig2 = act(k, "ROSIE", 1720, ROAD, A.merge(A.cower(t, -1), emo="scared", blink=1))
        headphones(c, rig2)
        rain_fx(k)
    elif a in ("ben_back", "hand_shake"):
        truck(k, TRUCK_STOP, 1)
        dent_front(c)
        rig2 = act(k, "ROSIE", 1640, ROAD, A.merge(A.kneel(-1, "shock"), blink=1 - seg(p, .5, .7)))
        headphones(c, rig2)
        jit = 4 * math.sin(t * 40)
        act(k, "BEN", 2080, F, A.merge(idle(k, -1, "shock"), look=(-.9, -.1), hood=True,
                                       reach={"l": (-.30 + jit / 400, -.62)}))
        rain_fx(k)
    elif a == "drive_away":
        q = seg(p, 0, 1)
        car_x = 300 + 1700 * q
        SEDAN.draw(c, car_x, ROAD, PPM, 1, dict(colour="silver", wheel_angle=t * 4))
        for j in range(3):
            box(c, car_x - 260 + j * 150, ROAD - 400, 130, 70, "b48a5a", 6)
        c.set_source_rgba(.05, .06, .15, .35); c.paint()
    elif a == "new_names":
        c.set_source_rgba(.05, .06, .15, .35); c.paint()
        for j, (old, new) in enumerate((("WELCOME TO", "MAPLE TOWN"), ("NEW SCHOOL", "WESTSIDE HIGH"), ("NAME", "BEN"))):
            pass
        SB.paper(c, 1200, 660, 620, 380, ["NEW SCHOOL FORM", "", "Name: Ben Walker", "Old name: Ben Hale"], size=30)
        line(c, ((1170, 762), (1400, 758)), "c63c3c", 7)


def street_day(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    if a == "grille_tape":
        return street(k)
    if a == "bus_lift":
        ang = -.07 * eout(seg(p, .1, .45))
        c.save(); c.translate(3400, ROAD); c.rotate(-ang); c.translate(-3400, -ROAD)
        BUS.draw(c, 1900, ROAD, PPM, -1, {})
        c.restore()
        lift = (3400 - 400) * math.sin(-ang)
        bump = (405, ROAD - 110 - lift)
        rig = act(k, "BEN", 230, ROAD, A.merge(idle(k, 1, "neutral"), look=(.4, -.6), hood=True,
                                                reach={"r": IT_reach(230, ROAD, HEIGHT["BEN"], bump), "l": (-.25, -.50)}))
        q = seg(p, .45, 1)
        if q > 0:
            CAT.draw(c, 900 - 550 * q, ROAD, PPM, -1, dict(pose="walking", phase=t * 2))
    elif a == "kitten_out":
        c.save(); c.translate(3400, ROAD); c.rotate(.07); c.translate(-3400, -ROAD)
        BUS.draw(c, 1900, ROAD, PPM, -1, {})
        c.restore()
        lift = (3400 - 400) * math.sin(.07)
        CAT.draw(c, 800 - 450 * p, ROAD, PPM, -1, dict(pose="walking", phase=t * 2))
        act(k, "BEN", 230, ROAD, A.merge(idle(k, 1, "smile"), look=(.6, .4), hood=True,
                                          reach={"r": IT_reach(230, ROAD, HEIGHT["BEN"], (405, ROAD - 320)), "l": (-.25, -.50)}))
    elif a == "measure" or a in ("maya_monster", "ben_grandma", "maya_laughs"):
        truck(k, TRUCK_STOP, 1)
        dent_front(c)
        for x in (1900, 2100):
            poly(c, ((x - 30, ROAD), (x + 30, ROAD), (x, ROAD - 90)), "ff8a2b")
        line(c, ((1800, ROAD - 300), (2400, ROAD - 320)), "f2d23c", 10)
        label(c, "POLICE LINE", 2100, ROAD - 312, 22, "2a2d35")
        if a == "measure":
            act(k, "MAYA", TRUCK_FRONT + 110, ROAD, A.merge(idle(k, -1, "neutral"), look=(-.9, -.4),
                                                       reach={"r": (-.42, -.95), "l": (-.30, -.70)}))
            rig = act(k, "BEN", 1760, ROAD, A.merge(idle(k, -1, "neutral"), look=(-.8, -.1), reach={"l": (-.15, -.47), "r": (.15, -.47)}))
            for hx, hy in rig["hands"].values():
                box(c, hx - 26, hy - 30, 52, 46, "23233a", 10)                  # hands deep in the jeans pockets
        else:
            mood = {"maya_monster": "happy", "ben_grandma": "smile", "maya_laughs": "laugh"}[a]
            if a == "maya_laughs":
                act(k, "MAYA", 1460, ROAD, A.merge(I.laugh_bounce(t), look=(.6, 0)))
                act(k, "BEN", 1700, ROAD, A.merge(idle(k, -1, "blush"), look=(-.8, -.1)))
                for j in range(2):
                    heart_shape(c, 1700 + 40 * j, ROAD - 520 - 60 * ((t * .8 + j * .5) % 1), 18)
            else:
                act(k, "MAYA", 1460, ROAD, talk(k, 1, mood) if a == "maya_monster" else idle(k, 1, "smile", look=(.8, -.1)))
                act(k, "BEN", 1700, ROAD, talk(k, -1, "smile", .4) if a == "ben_grandma" else idle(k, -1, "neutral", look=(-.8, -.1)))
    elif a == "black_car":
        SEDAN.draw(c, 1500, ROAD, PPM, -1, dict(colour="police_car"))
        act(k, "GUARD", 1150, ROAD, A.merge(idle(k, -1, "neutral"), look=(-.8, -.1), reach={"r": (.30, -.62)}))
        act(k, "TYLER", 650 + 150 * p, ROAD, walking(k, 1, .6, "smile"))
    elif a in ("flyers", "flyer_ins", "ben_passes"):
        c.set_source_rgba(.95, .55, .35, .12); c.paint()
        for x, y in ((1720, F - 560), (520, F - 600), (2150, F - 420)):
            if a != "flyer_ins":
                flyer(c, x, y, .6)
        if a == "flyers":
            act(k, "TMOM", 1600, F, A.merge(idle(k, 1, "sad"), look=(.7, -.4), reach={"r": (.30, -.90), "l": (.30, -.78)}))
        elif a == "flyer_ins":
            gradient(c, 0, 0, 2400, 1350, "6b6f7e", "3f4352")
            flyer(c, 1200, 680, 2.2)
        else:
            act(k, "BEN", 1000 + 700 * p, F, walking(k, 1, .8, "sad", hood=True))
            act(k, "TMOM", 2050, F, A.merge(idle(k, -1, "cry"), look=(-.6, .2)))


def flyer(c, x, y, s):
    box(c, x - 110 * s, y - 150 * s, 220 * s, 300 * s, "fbfbf6", 4 * s)
    label(c, "MISSING", x, y - 110 * s, int(40 * s), "c63c3c")
    oval(c, x, y - 20 * s, 50 * s, 50 * s, "1b1820")
    box(c, x - 60 * s, y + 30 * s, 120 * s, 40 * s, "c23a3a", 6 * s)
    label(c, "TYLER, 17", x, y + 100 * s, int(28 * s), "2a2d35")


def hallway(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    TV = (1560, 230, 440, 250)
    kind = {"tv_mystery": "mystery", "hall_watch": "mystery", "hall_phones": "hoodie", "hoodies": "hoodie"}.get(a, "hoodie")
    if k.shot.line["ch"] == "c02":
        kind = "school"
    elif k.shot.line["ch"] == "c08":
        kind = "paper"
    tv_screen(c, *TV, kind, t)
    if a == "tv_mystery":
        k.rigs["NEWS"] = {"head": (1560 + 60, 230 + 60, 30)}
    elif a in ("hall_watch", "hall_phones"):
        students(k, (500, 760, 1020, 1400, 1650, 1900), look=1, mood="shock" if a == "hall_watch" else "idle", seed=2)
        if a == "hall_phones":
            for x in (760, 1400):
                NM.phone(c, x + 60, F - 300, .35, lambda cc, x0, y0, w, h: box(cc, x0, y0, w, h, "2f6fc4", 2))
    elif a == "phone_views":
        gradient(c, 0, 0, 2400, 1350, "e4dccd", "bdb2a1")
        n = int(10_000_000 * eout(p))

        def inside(cc, x0, y0, w, h):
            box(cc, x0, y0, w, h, "2a3156", 0)
            box(cc, x0, y0 + h * .62, w, h * .2, "4a4f6a", 0)
            box(cc, x0 + w * .05, y0 + h * .36, w * .55, h * .27, "e8792e", 6)                       # truck
            box(cc, x0 + w * .45, y0 + h * .42, w * .18, h * .2, "f0a868", 4)
            for j in range(4):
                line(cc, ((x0 + w * .62, y0 + h * (.40 + .05 * j)), (x0 + w * .95, y0 + h * (.40 + .05 * j))), "5aa0ff", 6)   # blue blur
            for j in range(18):
                line(cc, ((x0 + (j * 37 % 100) / 100 * w, y0 + (j * 53 % 100) / 100 * h * .6),
                          (x0 + (j * 37 % 100) / 100 * w - 6, y0 + (j * 53 % 100) / 100 * h * .6 + 20)), "c9d3f0", 2)
            box(cc, x0, y0 + h * .82, w, h * .18, "1d1e23", 0)
            label(cc, f"{n:,} views", x0 + w / 2, y0 + h * .91, int(w * .1), "ffffff")
        NM.phone(c, 1200, 680, 4.0, inside)
        box(c, 1080, 1010, 240, 260, "1b1820", 90); box(c, 1000, 1150, 400, 260, NAVY, 60)         # hand + sleeve holding it
    elif a in ("hoodies",):
        students(k, (300, 560, 820, 1600, 1860, 2100), look=1, mood="walk", seed=5, blue=True)
        for j, x in enumerate((300, 560, 820, 1600, 1860, 2100)):
            pass
        act(k, "BEN", 950 + kdx(k, "BEN", .7), F, A.merge(walking(k, 1, .7, "sad"), coat="rain", hood=True))
    elif a == "raincoat":
        students(k, (700, 1700), look=1, seed=7, blue=True)
        act(k, "BEN", 1200, F, A.merge(idle(k, 1, "shame"), look=(.3, .3), coat="rain", hood=True))
    elif a == "school_wide":
        students(k, (400, 700, 1600, 1900, 2150), mood="walk", seed=1)
        act(k, "BEN", 950 + kdx(k, "BEN", .55), F, carry_pose(k))
    elif a in ("backpack", "omar_ok", "leg_day"):
        ben_x, omar_x = (1050, 1350) if a != "leg_day" else (1150, 1450)
        rig = act(k, "BEN", ben_x + (kdx(k, "BEN", .55) if a == "backpack" else 0), F, A.merge(carry_pose(k),
                  **({"mouth": 0} if a != "leg_day" else {}), emo="sad" if a != "leg_day" else "smile"))
        bag(c, rig)
        act(k, "OMAR", omar_x + (kdx(k, "BEN", .55) if a == "backpack" else 0), F, talk(k, -1, "neutral", .5) if a == "omar_ok" else
            (walking(k, 1, .55) if a == "backpack" else idle(k, -1, "neutral", look=(-.8, -.1))))
    elif a == "door_fail":
        label(c, "PULL", 820, 700, 40, "c63c3c")
        push = math.sin(t * 6) * .04
        act(k, "BEN", 960, F, A.merge(idle(k, -1, "angry"), look=(-.9, -.1), lean=-.06 - push,
                                      reach={"l": (-.30, -.64), "r": (-.27, -.56)}))
        act(k, "OMAR", 1350, F, A.merge(A.arms_crossed(-1, "neutral"), look=(-.8, -.1)))
    elif a in ("maya_hire", "ben_me", "maya_perfect", "hired"):
        mx = 1150 if a != "hired" else 950 + kdx(k, "MAYA", .8)
        bx = 1480 if a != "hired" else 1280 + kdx(k, "MAYA", .8)
        if a == "hired":
            act(k, "MAYA", mx + 260, F, walking(k, 1, .8, "happy"))
            act(k, "BEN", bx - 250, F, A.merge(walking(k, 1, .8, "shock")))
            badge(c, bx - 250, F - 300)
        else:
            act(k, "MAYA", mx, F, talk(k, 1, "smile", .6) if a in ("maya_hire", "maya_perfect") else idle(k, 1, "smile", look=(.8, -.1)))
            act(k, "BEN", bx, F, talk(k, -1, "shock", .4) if a == "ben_me" else idle(k, -1, "shock" if a == "maya_hire" else "blush",
                                                                                   look=(-.8, -.1)))
    elif a in ("maya_sleeve", "hole_ins", "maya_leaves"):
        if a == "hole_ins":
            gradient(c, 0, 0, 2400, 1350, "2f6fc4", "2563ad")
            for j in range(8):
                line(c, ((0, 300 + j * 110), (2400, 280 + j * 110)), "3a7ad0", 4)
            HC.sleeve_heart(c, {"collar": (1350 + 300, 300), "hands": {"l": (1350 - 400, 1300)}}, 6000, "hole")
            return
        act(k, "BEN", 1450, F, A.merge(idle(k, -1, "neutral"), look=(-.8, -.1)), heart="hole")
        mx = 1150 - (500 * ease(seg(p, .2, 1)) if a == "maya_leaves" else 0)
        act(k, "MAYA", mx, F, walking(k, -1, .7, "sad") if a == "maya_leaves" else A.merge(idle(k, 1, "neutral"), look=(.9, .2)))
    elif a in ("omar_finds", "omar_trust", "nothing_tell"):
        ox, arrived = 1100, True
        if a == "omar_finds":
            ox = 650 + kdx(k, "OMAR", .8); arrived = ox >= 1100; ox = min(ox, 1100)
        act(k, "OMAR", ox, F, talk(k, 1, "angry", .8) if a == "omar_trust" else (
            walking(k, 1, .8, "angry") if not arrived else idle(k, 1, "angry" if a == "omar_finds" else "sad", look=(.8, -.1))))
        act(k, "BEN", 1450, F, talk(k, -1, "sad", .3) if a == "nothing_tell" else idle(k, -1, "shame", look=(-.6, .3)))
    elif a == "page_tease":
        gradient(c, 0, 0, 2400, 1350, "d9cfbf", "b9ad99")
        front_page(c, 1200, 760, .85, blank=True)
    elif a in ("front_page", "paper_read"):
        if a == "front_page":
            gradient(c, 0, 0, 2400, 1350, "d9cfbf", "b9ad99")
            front_page(c, 1200, 760, .85)
        else:
            students(k, (450, 750, 1650, 1950), look=1, seed=4)
            for x in (450, 750, 1650, 1950):
                box(c, x - 40 + (30 if x < 1200 else -110), F - 300, 80, 100, "fbfbf6", 4)
            act(k, "BEN", 1200, F, A.merge(idle(k, 1, "smile")), heart="hole")
    elif a in ("maya_assist", "still_am"):
        act(k, "MAYA", 1150, F, talk(k, 1, "smile", .6) if a == "maya_assist" else A.merge(idle(k, 1, "blush"), look=(.8, -.1)))
        act(k, "BEN", 1450, F, talk(k, -1, "blush", .3) if a == "still_am" else idle(k, -1, "smile", look=(-.8, -.1)), heart="hole")
        if a == "still_am" and p > .6:
            heart_shape(c, 1300, F - 560 - 40 * p, 22)


def carry_pose(k):
    """Backpack hugged at the chest with both arms (not low), knees a little bent."""
    return A.merge(walking(k, 1, .55, "sad"), reach={"l": (.14, -.66), "r": (.30, -.66)}, lean=.05)


def bag(c, rig):
    (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
    x, y = (lx + rx) / 2, max(ly, ry)
    box(c, x - 70, y - 25, 140, 150, "c0453b", 26)
    box(c, x - 50, y + 55, 100, 50, "a3362e", 12)


def badge(c, x, y):
    box(c, x - 35, y - 22, 70, 46, "fbfbf6", 6)
    label(c, "PRESS", x, y, 16, "c63c3c")


def front_page(c, x, y, s, blank=False):
    box(c, x - 520 * s, y - 640 * s, 1040 * s, 1100 * s, "f5f1e6", 6)
    label(c, "THE HAWK TIMES", x, y - 570 * s, int(56 * s), "2a2533")
    line(c, ((x - 480 * s, y - 520 * s), (x + 480 * s, y - 520 * s)), "2a2533", 4)
    label(c, "HIS NAME", x, y - 420 * s, int(118 * s), "1a1a1e")
    label(c, "IS ????" if blank else "IS BEN", x, y - 290 * s, int(118 * s), "1a1a1e")
    if blank:
        box(c, x - 420 * s, y - 210 * s, 840 * s, 420 * s, "3a3a44", 8)
        label(c, "?", x, y, int(260 * s), "ffd257")
        return
    box(c, x - 420 * s, y - 210 * s, 840 * s, 420 * s, "9fb3cf", 8)
    oval(c, x, y - 40 * s, 80 * s, 80 * s, "1b1820")
    box(c, x - 110 * s, y + 40 * s, 220 * s, 170 * s, NAVY, 30 * s)
    heart_shape(c, x - 80 * s, y + 90 * s, 14 * s)
    label(c, "by Maya Cruz, Editor", x, y + 270 * s, int(34 * s), "4a4458")


def gym(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    RX = 1200
    bent = a in ("hook_bent", "omar_hook") or k.shot.line["ch"] != "c02"
    # ceiling hook + rope
    box(c, RX - 40, 0, 80, 40, "6d7480", 6)
    if bent:
        line(c, ((RX, 40), (RX + 10, 70), (RX + 60, 95), (RX + 40, 120)), "9aa1ae", 14)
    else:
        line(c, ((RX, 40), (RX, 110)), "9aa1ae", 14)
    def rope(bottom):
        x0 = RX + (40 if bent else 0)
        line(c, ((x0, 120), (RX, bottom)), "c9a46a", 18)
        for y in range(140, int(bottom), 40):
            xm = x0 + (RX - x0) * (y + 9 - 120) / max(1, bottom - 120)
            line(c, ((xm - 8, y), (xm + 8, y + 18)), "a5824e", 3)
    if a in ("rope_fail", "rope_slide", "rope_climb", "ben_dangle", "class_laughs", "coach_rope"):
        rope(F - 20)
        students(k, (300, 500, 700, 2000, 2200) if a != "coach_rope" else (350, 550, 2050, 2250), look=1 if a != "coach_rope" else None,
                 mood="laugh" if a in ("rope_fail", "class_laughs", "rope_slide") else "idle", seed=3)
        h = HEIGHT["BEN"]
        if a == "coach_rope":
            act(k, "COACH", 1600, F, A.merge(A.shout(t, -1), emo="angry"))
            act(k, "BEN", 1250, F, idle(k, 1, "shock", look=(.8, -.2)))
            return
        if a == "rope_climb":
            lift = 40 * ease(seg(p, 0, .4)) - 40 * ease(seg(p, .6, 1))
        else:
            lift = 40 * (1 - ease(seg(p, 0, .8))) if a == "rope_slide" else 20 + 6 * math.sin(t * 3)
        floor = F - lift
        grip = floor - h * 1.08
        act(k, "BEN", RX + 22, floor, A.merge(idle(k, -1, "shock" if a != "ben_dangle" else "blush"), look=(-.2, -.8),
                                              reach={"l": (-.06, -1.10), "r": (.02, -1.18)}))
        if a in ("rope_fail", "class_laughs"):
            act(k, "TYLER", 1720, F, A.merge(talk(k, -1, "laugh", .8) if a == "rope_fail" else I.laugh_bounce(t),
                                             reach={"r": (-.45, -.75)}))
    elif a in ("palm_ins",):
        gradient(c, 0, 0, 2400, 1350, "e9c9a1", "d8b088")
        palm(c, 1200, 800, .78)
    elif a in ("hook_bent", "omar_hook"):
        rope(1350)
        if a == "omar_hook":
            act(k, "OMAR", 1000, F, A.merge(idle(k, 1, "shock"), look=(.4, -.9)))


def palm(c, x, y, s):
    """Big open hand (glove-like, ball-head style skin = dark) with the grille's stripe marks pressed in."""
    col = "2a2530"
    oval(c, x, y, 300 * s, 330 * s, col)
    for j, (dx, ln) in enumerate(((-210, 300), (-75, 380), (60, 370), (190, 300))):
        box(c, x + dx * s - 55 * s, y - (300 + ln) * s, 110 * s, ln * s + 120 * s, col, 55 * s)
    box(c, x + 240 * s, y - 120 * s, 260 * s, 110 * s, col, 55 * s)
    box(c, x - 340 * s, y + 200 * s, 680 * s, 400 * s, NAVY, 60 * s)               # hoodie cuff
    for j in range(5):                                                               # grille stripes, pressed in
        yy = y - 140 * s + j * 62 * s
        box(c, x - 230 * s, yy, 460 * s, 22 * s, "5b6270", 10 * s)
        box(c, x - 230 * s, yy, 460 * s, 7 * s, "8d95a4", 4 * s)


def cafeteria(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    TBL = 1640
    top = F - .76 * PPM
    if a in ("tyler_calls", "tyler_wins", "ben_sits_down", "wrestle_soft", "wrestle_hard", "wrestle_lose", "dent_ins", "tray_cover"):
        students(k, (300, 520, 2150), look=1, seed=6, mood="laugh" if a in ("tyler_wins", "wrestle_lose") else "idle")
    if a == "tyler_calls":
        act(k, "TYLER", 1150, F, A.merge(talk(k, 1, "happy", .9), reach={"r": (.40, -1.0)}))
        act(k, "BEN", 1650, F, A.merge(idle(k, -1, "shock"), look=(-.8, -.1)))
    elif a in ("tyler_wins", "ben_sits_down", "wrestle_soft", "wrestle_hard", "wrestle_lose"):
        opp = "BEN" if a.startswith("wrestle") or a == "ben_sits_down" else "KID"
        WX = TBL
        lx, rx = WX - 250, WX + 250
        if a == "tyler_wins":
            tilt = .9 * ease(seg(p, .2, .6))
        elif a == "wrestle_soft":
            tilt = .08 * math.sin(t * 2)
        elif a == "wrestle_hard":
            tilt = -.35 * ease(seg(p, .2, .5)) + .35 * ease(seg(p, .6, .9))
        elif a == "wrestle_lose":
            tilt = .9 * ease(seg(p, .2, .6))
        else:
            tilt = 0
        ex, ey = WX, top - 14                                   # both elbows meet here on the table
        hx, hy = ex - 110 * math.sin(tilt), ey - 110 * math.cos(tilt)
        chair_sit(k, "TYLER", rx, -1, A.merge(idle(k, -1, "angry" if a != "tyler_wins" else "laugh"), look=(-.8, .3), lean=-.10,
                  reach={"l": (-.62, -.48), "r": (-.30, -.30)}))
        if opp == "BEN":
            emo = {"wrestle_soft": "neutral", "wrestle_hard": "shock", "wrestle_lose": "smile", "ben_sits_down": "neutral"}[a]
            chair_sit(k, "BEN", lx, 1, A.merge(idle(k, 1, emo), look=(.8, .3), lean=.10, reach={"r": (.62, -.48), "l": (.30, -.30)}))
        else:
            chair_sit(k, "KID", lx, 1, A.merge(idle(k, 1, "shock"), lean=.10, reach={"r": (.62, -.48), "l": (.30, -.30)}),
                      extra_ch=I.Ch("KID", "9a8f84", hair="cap"))
        wrestle_table(c, WX, top)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        line(c, ((ex - 14, ey), (hx - 6, hy)), NAVY if opp == "BEN" else "9a8f84", 30)        # forearms up from the elbows
        line(c, ((ex + 14, ey), (hx + 6, hy)), "c23a3a", 30)
        oval(c, hx, hy, 30, 26, "1b1820")
        if opp != "BEN":
            for j in range(5):
                box(c, WX + 60 + j * 18, top - 30, 60, 12, "8fbf7a", 3)
        if a == "wrestle_hard" and .4 < p < .65:
            for j in range(4):
                line(c, ((WX - 80 + j * 50, top), (WX - 60 + j * 50, top + 60)), "3a2a22", 4)
            SB.impact(c, WX, top, 60, "ffffff")
        if a == "wrestle_lose" and p > .6:
            handprint(c, WX - 40, top - 2, .3, "9a6c40", "d9b07a")
    elif a in ("dent_ins", "tray_cover"):
        gradient(c, 0, 0, 2400, 1350, "c9cfd2", "9ea6ab")
        box(c, 400, 700, 1600, 400, "e0dccf", 20)
        handprint(c, 1200, 960, 1.9, "c9c2b0", "f7f3e8")
        if a == "tray_cover":
            q = eout(seg(p, .1, .6))
            ty = 220 + 500 * q
            box(c, 850, ty - 20, 700, 420, "4f8fb5", 24)
            box(c, 890, ty, 620, 380, "6aa6c8", 18)
            oval(c, 1050, ty + 130, 90, 70, "f2e6c8"); box(c, 1250, ty + 60, 160, 140, "e3a95a", 14)
    elif a in ("maya_writes", "maya_close", "ben_looks"):
        r = chair_sit(k, "MAYA", 950, 1, A.merge(idle(k, 1, "neutral"), look=(.3, .6), reach={"l": (.30, -.52), "r": (.40, -.50)}))
        nx, ny = r["hands"]["l"]
        poly(c, ((nx - 10, ny + 6), (nx + 90, ny + 6), (nx + 100, ny + 22), (nx - 20, ny + 22)), "fbfbf6")
        hx, hy = r["hands"]["r"]
        line(c, ((hx, hy), (hx - 6, hy + 18)), "2a2533", 5)
        act(k, "BEN", 1450, F, A.merge(idle(k, -1, "blush"), look=(-.9, -.1)))
        if a == "ben_looks":
            for j in range(3):
                heart_shape(c, 1450 + 30 * j - 30, F - 560 - 80 * ((t * .6 + j * .33) % 1), 16)
    elif a in ("bathroom",):
        x = 1300 - 900 * ease(seg(p, .1, .8))
        act(k, "BEN", x, F, running(k, -1, 1.1, "shock", reach={"l": (.10, -.55), "r": (.16, -.55)}))
        act(k, "OMAR", 1700, F, A.merge(idle(k, -1, "shock"), look=(-.9, -.1)))
        box(c, 140, 420, 180, 80, "4f8fb5", 8); label(c, "RESTROOM", 230, 460, 24, "ffffff")
    elif a == "omar_doctor":
        act(k, "OMAR", 1100, F, talk(k, 1, "angry", .5))
        act(k, "BEN", 1400, F, A.merge(idle(k, -1, "blush"), look=(-.8, -.1)))
    elif a == "omar_dent":
        handprint(c, TBL - 60, top - 4, .35, "c9c2b0", "f7f3e8")
        act(k, "OMAR", TBL + 200, F, A.merge(idle(k, -1, "shock"), look=(-.7, .6), lean=-.08, reach={"r": (-.36, -.48)}))
    elif a in ("no_seat", "omar_seat"):
        sit_chair(k, "OMAR", 1500, -1, A.merge(idle(k, -1, "sad" if a == "no_seat" else "smile"), look=(-.8, -.1)))
        if a == "no_seat":
            box(c, 1220, F - 300, 120, 120, "5a8a5a", 20)                   # Omar's bag on the empty chair
            CHAIR.draw(c, 1280, F, PPM, 1, {})
            act(k, "BEN", 900, F, A.merge(idle(k, 1, "sad"), look=(.8, -.1), reach={"l": (.20, -.62), "r": (.36, -.62)}))
            box(c, k.rigs["BEN"]["hands"]["l"][0] - 30, k.rigs["BEN"]["hands"]["l"][1] - 20, 200, 30, "4f8fb5", 8)
        else:
            sit_chair(k, "BEN", 1250, 1, A.merge(idle(k, 1, "happy"), look=(.8, -.1)))
            act(k, "TYLER", 1900, F, A.merge(idle(k, -1, "smile"), look=(-.8, -.1)))


def chair_sit(k, who, x, d, pose, scale=1., extra_ch=None):
    """Chair asset + seated rig on its seat point (seat from CHAIR.meta: 0.45 m high)."""
    CHAIR.draw(k.c, x, F, PPM, d, {})
    seat = (x + .032 * PPM * d, F - .45 * PPM)
    h = HEIGHT[who] * scale if who in HEIGHT else 430 * scale
    pz = K.seated_pose(seat, F, h, A.merge(pose, face=.6 * d))
    if extra_ch is not None:
        return I.draw_char(k.c, extra_ch, seat[0], F, h, finish(k, who, pz), .24)
    return act(k, who, seat[0], F, pz, scale=scale)


def wrestle_table(c, x, top):
    for sx in (-1, 1):
        box(c, x + sx * 140 - 12, top, 24, F - top, "8a6a4a", 4)
    box(c, x - 190, top - 16, 380, 30, "b48a5a", 8)


def IT_reach(x, floor, h, pt, hh=None):
    """World point → reach coords (fraction of height, relative to the feet)."""
    h = hh or h
    return ((pt[0] - x) / h, (pt[1] - floor) / h)


def kitchen(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    night = k.shot.stage == "kitchen_night"
    if a in ("jar_ask", "jar_strain", "too_tight", "jar_open", "loosened", "house_dream", "shh", "jar_ask2", "two_fingers", "eye_roll",
             "alarm_box", "end_wide", "rosie_sews"):
        S.LS.kitchen_table(c)
    if a in ("jar_ask", "jar_ask2"):
        rig = act(k, "ROSIE", 1550, F, A.merge(talk(k, -1, "angry", .5), reach={"r": (-.40, -.62)}))
        jar(c, rig["hands"]["r"][0] - 10, rig["hands"]["r"][1] + 30, .9)
        act(k, "BEN", 1180, F, idle(k, 1, "neutral", look=(.8, -.1)), heart="new" if a == "jar_ask2" else "patch")
    elif a in ("jar_strain", "too_tight"):
        sh = 5 * math.sin(t * 30)
        rig = act(k, "BEN", 1200, F, A.merge(idle(k, 1, "angry"), look=(.3, .4), reach={"l": (.18 + sh / 400, -.66), "r": (.30 + sh / 400, -.66)},
                                             **({"mouth": .4} if a == "jar_strain" else {})))
        jar(c, (rig["hands"]["l"][0] + rig["hands"]["r"][0]) / 2, rig["hands"]["r"][1] + 40, .9)
        hx, hy, r = rig["head"]
        c.set_source_rgba(.85, .2, .2, .25 + .15 * math.sin(t * 6)); c.arc(hx, hy, r * 1.02, 0, math.tau); c.fill()
        act(k, "ROSIE", 1600, F, A.merge(A.arms_crossed(-1, "neutral"), look=(-.8, -.1)))
    elif a == "jar_tap":                                             # under the table: jar on Ben's knees, one finger taps
        gradient(c, 0, 0, 2400, 1350, "4a3a2e", "2c231c")
        box(c, 0, 135, 2400, 150, "8a5a36", 0); box(c, 0, 270, 2400, 20, "6a4428", 0)      # table underside
        for x in (400, 2000):
            box(c, x - 30, 285, 60, 1100, "6a4428", 0)                                       # table legs
        box(c, 500, 1000, 1400, 260, "2b2b41", 120)                                          # Ben's knees
        box(c, 300, 760, 640, 170, NAVY, 80); box(c, 900, 760, 170, 200, "1b1820", 80)      # left arm holds the jar
        jar(c, 1150, 1010, 2.2)
        q = seg(p, .3, .5)
        tap = 30 * math.sin(q * math.pi)
        box(c, 1450, 520, 640, 150, NAVY, 70)                                                # right arm from the right
        box(c, 1330, 520 + tap, 170, 140, "1b1820", 70)                                     # fist
        box(c, 1185, 578 + tap, 180, 44, "1b1820", 22)                                      # one finger on the lid
        if p > .55:
            label(c, "POP!", 1650, 430, 100, "ffd257")
    elif a in ("jar_open", "loosened"):
        rig = act(k, "ROSIE", 1550, F, A.merge(talk(k, -1, "happy", .6) if a == "loosened" else idle(k, -1, "happy"),
                                               reach={"r": (-.30, -.62), "l": (-.18, -.80)}))
        jar(c, rig["hands"]["r"][0], rig["hands"]["r"][1] + 30, .9, open_=1., lid_at=rig["hands"]["l"])
        act(k, "BEN", 1180, F, A.merge(idle(k, 1, "smile"), look=(.8, -.1)))
    elif a == "house_dream":
        act(k, "BEN", 1200, F, A.merge(idle(k, 1, "smile"), look=(.4, -.6)))
        cx, cy = 1640, 600
        for j, (dx, dy, r) in enumerate(((0, 0, 260), (-180, 60, 180), (180, 70, 190), (-40, -140, 170))):
            oval(c, cx + dx, cy + dy, r, r * .8, "fbfbf6")
        for j in range(3):
            oval(c, 1330 + j * 70, 620 - j * 60, 18 + 8 * j, 14 + 6 * j, "fbfbf6")
        q = seg(p, .2, .9)
        hx, hy = cx - 200 + 400 * q, cy + 80 - 160 * math.sin(q * math.pi)
        c.save(); c.translate(hx, hy); c.rotate(q * 2.5)
        box(c, -70, -40, 140, 100, "d98b6a", 6); poly(c, ((-85, -40), (85, -40), (0, -110)), "8a4a3a"); box(c, -18, 10, 36, 50, "6a4a3a", 3)
        c.restore()
        label(c, "→  NEXT TOWN", cx + 160, cy + 200, 30, "6b6177")
    elif a == "shh":
        rig = act(k, "BEN", 1180, F, A.merge(idle(k, 1, "smile"), look=(0, 0), reach={"r": (.06, -.86)}))
    elif a == "heart_ins":
        gradient(c, 0, 0, 2400, 1350, "2f6fc4", "2563ad")
        for j in range(8):
            line(c, ((0, 300 + j * 110), (2400, 280 + j * 110)), "3a7ad0", 4)
        heart_shape(c, 1200, 760, 150)
        for j in range(9):
            a2 = j / 9 * math.tau
            line(c, ((1200 + 210 * math.cos(a2), 740 + 200 * math.sin(a2)), (1200 + 240 * math.cos(a2 + .1), 740 + 230 * math.sin(a2 + .1))), "f7f2ea", 6)
    elif a == "little_rosie":
        brig = act(k, "BEN", 1390, F, A.merge(idle(k, -1, "smile"), look=(-.8, .4), reach={"l": (-.30, -.58)}), scale=.6)
        sx, sy = HC.sleeve_point(brig, HEIGHT["BEN"] * .6)
        rx = 1390 - 150
        rig = act(k, "ROSIE", rx, F, A.merge(idle(k, 1, "happy"), look=(.8, .2),
                                             reach={"r": IT_reach(rx, F, HEIGHT["ROSIE"] * .5, (sx - 6, sy + 4)), "l": IT_reach(rx, F, HEIGHT["ROSIE"] * .5, (sx - 20, sy + 20))}),
                  scale=.5)
        heart_shape(c, sx, sy, 9)
        hx, hy = rig["hands"]["r"]
        line(c, ((hx, hy), (hx + 10, hy - 26)), "c9ccd3", 3)
    elif a == "alarm_box":
        rig = act(k, "MOM", 1650, F, A.merge(idle(k, -1, "neutral"), look=(-.8, -.1), reach={"l": (-.22, -.52), "r": (.10, -.52)}))
        x = (rig["hands"]["l"][0] + rig["hands"]["r"][0]) / 2
        y = rig["hands"]["r"][1]
        box(c, x - 130, y - 80, 260, 150, "c9a46a", 8)
        label(c, "ALARM CLOCKS", x, y - 40, 24, "3a2a1a"); label(c, "x10", x, y + 10, 40, "c63c3c")
        for hx, hy in (rig["hands"]["l"], rig["hands"]["r"]):
            oval(c, hx, hy, 18, 16, "1b1820")
        act(k, "BEN", 1150, F, A.merge(idle(k, 1, "blush"), look=(.8, -.1)))
    elif a in ("sew_new",):
        gradient(c, 0, 0, 2400, 1350, "2f6fc4", "2563ad")
        for j in range(8):
            line(c, ((0, 300 + j * 110), (2400, 280 + j * 110)), "3a7ad0", 4)
        heart_shape(c, 1200, 760, 300 + 10 * math.sin(t * 3))
        q = (t * .8) % 1
        line(c, ((1450 - 200 * q, 500 + 200 * q), (1550 - 200 * q, 420 + 200 * q)), "c9ccd3", 8)
        line(c, ((1450 - 200 * q, 500 + 200 * q), (1250, 680)), "ff6fa8", 3)
    elif a == "rosie_sews":
        brig = act(k, "BEN", 1150, F, A.merge(idle(k, 1, "smile"), look=(.8, .1), reach={"l": (.30, -.62)}))
        sx, sy = HC.sleeve_point(brig, HEIGHT["BEN"])
        rig = act(k, "ROSIE", 1400, F, A.merge(idle(k, -1, "happy"), look=(-.6, .4),
                                               reach={"l": IT_reach(1400, F, HEIGHT["ROSIE"], (sx + 30, sy)), "r": IT_reach(1400, F, HEIGHT["ROSIE"], (sx + 60, sy - 30))}))
        hx, hy = rig["hands"]["r"]
        line(c, ((hx, hy), (hx - 20, hy - 40)), "c9ccd3", 4); line(c, ((hx - 20, hy - 40), (sx, sy)), "ff6fa8", 2)
    elif a in ("two_fingers", "eye_roll"):
        rig = act(k, "BEN", 1180, F, A.merge(idle(k, 1, "smile"), look=(.5, .2), reach={"r": (.36, -.66), "l": (.14, -.74)}))
        jar(c, rig["hands"]["r"][0], rig["hands"]["r"][1] + 40, .9, open_=1. if p > .3 else 0., lid_at=rig["hands"]["l"])
        rr = act(k, "ROSIE", 1550, F, A.merge(A.arms_crossed(-1, "neutral"), look=(0, -1.0) if a == "eye_roll" else (-.8, -.1)))
        if a == "eye_roll":
            hx, hy, r = rr["head"]
            c.save(); c.new_path(); c.arc(hx, hy - r * 1.25, r * .6, math.pi * 1.1, math.pi * 1.9)
            c.set_source_rgb(*I.C("2a2533")); c.set_line_width(5); c.stroke(); c.restore()
        if a == "eye_roll":
            act(k, "MOM", 1850, F, A.merge(I.laugh_bounce(t), look=(-.6, 0)))
            act(k, "DAD", 850, F, A.merge(I.laugh_bounce(t + .2), look=(.6, 0)))
    elif a == "end_wide":
        act(k, "DAD", 800, F, A.merge(idle(k, 1, "happy"), look=(.8, -.1)))
        act(k, "BEN", 1150, F, A.merge(idle(k, 1, "smile"), look=(.3, 0)), heart="new")
        act(k, "ROSIE", 1450, F, A.merge(idle(k, -1, "happy"), look=(-.8, -.1)))
        act(k, "MOM", 1750, F, A.merge(idle(k, -1, "smile"), look=(-.8, -.1)))
    elif a in ("mom_grip", "mom_grip2", "ben_upset", "remember"):
        mx, bx = 1150, 1420
        brig = draw(c, "BEN", bx, F, finish(k, "BEN", A.merge(talk(k, -1, "sad", .6) if a == "ben_upset" else idle(k, -1, "sad"),
                                                            look=(-.8, -.1), reach={"r": (-.30, -.50)})), heart=heart_state(k))
        k.rigs["BEN"] = brig
        wx, wy = brig["hands"]["r"]
        act(k, "MOM", mx, F, A.merge(talk(k, 1, "scared", .5) if a in ("mom_grip", "mom_grip2", "remember") and k.shot.dialogue else idle(k, 1, "scared"),
                                     look=(.8, -.1), reach={"r": IT_reach(mx, F, HEIGHT["MOM"], (wx - 6, wy))}))
        if night:
            halo(c, 1290, 640, 520, 420, "ffc37a", .12)


def bedroom(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    night = k.shot.stage == "bedroom_night"
    if a in ("alarm", "alarm_tap", "one_clock"):
        box(c, 1490, F - 260, 160, 260, "9a6a44", 10)                       # nightstand
        ring = a != "one_clock" and p < (.55 if a == "alarm_tap" else 1)
        sh = 6 * math.sin(t * 50) if ring else 0
        clock(c, 1570 + sh, F - 330, 1.0, ring)
        if a == "alarm":
            IT.lie_in_bed(BED, c, 1100, F, PPM, "BEN", 1, height=HEIGHT["BEN"] / PPM, pose=finish(k, "BEN", A.merge(idle(k, 1, "neutral"), blink=1)))
        else:
            q = seg(p, .2, .5)
            hx = 1400 + 160 * q
            oval(c, hx, F - 330, 40, 30, "1b1820")                         # one careful finger-tip hand
            box(c, hx - 180, F - 350, 180, 40, NAVY, 18)
            if a == "one_clock" or p > .55:
                label(c, "click.", 1700, F - 420, 40, "6b6177")
            if a == "one_clock":
                label(c, "DAY 31", 1380, F - 380, 48, "2a2533")
    elif a == "broken_clocks":
        gradient(c, 0, 0, 2400, 1350, "c9a46a", "9a7a4a")
        rnd = random.Random(4)
        for j in range(22):
            x, y = 500 + (j % 7) * 230 + rnd.uniform(-30, 30), 600 + (j // 7) * 170 + rnd.uniform(-20, 20)
            clock(c, x, y, 1.0 + rnd.uniform(-.1, .2), False, broken=True, ang=rnd.uniform(-.6, .6))
        label(c, "41", 2000, 330, 160, "c63c3c")
    elif a in ("drone_window", "curtains"):
        WX, WY = 660, 480
        q = seg(p, .3, .9) if a == "curtains" else 0
        drone(c, WX + 40 * math.sin(t), WY + 20 * math.cos(t * 1.3), .9, blink=t)
        for s in (-1, 1):
            box(c, WX + s * 260 - (130 if s > 0 else 0) - s * 120 * q, WY - 200, 130 + 120 * q, 420, "6a5a9a", 8)
        IT.lie_in_bed(BED, c, 1150, F, PPM, "BEN", -1, height=HEIGHT["BEN"] / PPM, sitting=True,
                      pose=finish(k, "BEN", A.merge(idle(k, -1, "scared"), look=(-.9, -.4))))
        k.rigs["BEN"] = {"head": (1150 - .08 * HEIGHT["BEN"], F - .70 * HEIGHT["BEN"], 66)}
        if a == "curtains":
            act(k, "MOM", 900, F, A.merge(idle(k, -1, "scared"), look=(-.9, -.2), reach={"l": (-.40, -.95), "r": (-.30, -.95)}))
    elif a == "birthday":
        IT.lie_in_bed(BED, c, 1150, F, PPM, "BEN", 1, height=HEIGHT["BEN"] / PPM, sitting=True,
                      pose=finish(k, "BEN", A.merge(idle(k, 1, "sad"), look=(.6, .4))))
        cal(c, 1650, 620, .5)
    elif a == "calendar_ins":
        gradient(c, 0, 0, 2400, 1350, "b9b0d6", "8f86b0")
        cal(c, 1200, 680, 1.6)


def cal(c, x, y, s):
    box(c, x - 260 * s, y - 300 * s, 520 * s, 600 * s, "fbfbf6", 10 * s)
    box(c, x - 260 * s, y - 300 * s, 520 * s, 110 * s, "c63c3c", 10 * s)
    label(c, "DECEMBER", x, y - 245 * s, int(56 * s), "ffffff")
    for j in range(28):
        cx, cy = x - 210 * s + (j % 7) * 70 * s, y - 130 * s + (j // 7) * 100 * s
        label(c, str(j + 1), cx, cy, int(30 * s), "2a2533")
        if j == 22:
            c.save(); c.new_path(); c.arc(cx, cy, 34 * s, 0, math.tau); c.set_source_rgb(*I.C("c63c3c")); c.set_line_width(5 * s); c.stroke(); c.restore()
            label(c, "me", cx, cy + 40 * s, int(22 * s), "c63c3c")


def clock(c, x, y, s, ring, broken=False, ang=0.):
    c.save(); c.translate(x, y); c.rotate(ang)
    for sx in (-1, 1):
        oval(c, sx * 42 * s, -62 * s, 22 * s, 18 * s, "c9483f")
    oval(c, 0, 0, 72 * s, 72 * s, "c9483f"); oval(c, 0, 0, 58 * s, 58 * s, "fbfbf6")
    line(c, ((0, 0), (0, -40 * s)), "2a2533", 5 * s); line(c, ((0, 0), (28 * s, 10 * s)), "2a2533", 5 * s)
    if broken:
        line(c, ((-50 * s, -20 * s), (-10 * s, 5 * s), (30 * s, -30 * s), (50 * s, 20 * s)), "2a2533", 3 * s)
        line(c, ((60 * s, 40 * s), (100 * s, 60 * s), (80 * s, 90 * s)), "9aa1ae", 4 * s)
    c.restore()
    if ring:
        for j in range(3):
            line(c, ((x + 90 * s + j * 20, y - 60 * s), (x + 120 * s + j * 22, y - 90 * s)), "2a2533", 5)
            line(c, ((x - 90 * s - j * 20, y - 60 * s), (x - 120 * s - j * 22, y - 90 * s)), "2a2533", 5)


def drone(c, x, y, s, blink=0.):
    box(c, x - 90 * s, y - 20 * s, 180 * s, 40 * s, "2a2d35", 14 * s)
    for sx in (-1, 1):
        line(c, ((x + sx * 90 * s, y - 10 * s), (x + sx * 150 * s, y - 40 * s)), "2a2d35", 8 * s)
        oval(c, x + sx * 150 * s, y - 46 * s, 70 * s, 8 * s, "9aa1ae")
    on = (blink * 2) % 1 < .55
    oval(c, x, y + 26 * s, 16 * s, 16 * s, "ff3b3b" if on else "6a1a1a")
    if on:
        halo(c, x, y + 26 * s, 60 * s, 60 * s, "ff3b3b", .55)
    label(c, "K", x - 50 * s, y + 2 * s, int(22 * s), "d7dae0")


def city(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    rnd = random.Random(7)
    low = {"drones": 0, "drones_low": 260, "drone_close": 0}[a]
    for j in range(46):
        x0, y0 = rnd.uniform(-100, 2500), rnd.uniform(80, 560) + low
        sp = rnd.uniform(20, 60)
        x = (x0 + sp * t) % 2600 - 100
        s = rnd.uniform(.18, .34)
        drone(c, x, y0 + 10 * math.sin(t + j), s, blink=t + j * .13)
        if j % 6 == 0:
            g = cairo.LinearGradient(x, y0, x, 1080)
            g.add_color_stop_rgba(0, 1, .25, .25, .25); g.add_color_stop_rgba(1, 1, .25, .25, 0)
            c.set_source(g); c.move_to(x - 6, y0); c.line_to(x - 90, 1080); c.line_to(x + 90, 1080); c.line_to(x + 6, y0); c.close_path(); c.fill()
    if a == "drone_close":
        x = 1100 + 120 * math.sin(t * .6)
        drone(c, x, 520, 2.6, blink=t)
        sw = math.sin(t * 1.2) * 400
        g = cairo.LinearGradient(x, 600, x + sw, 1300)
        g.add_color_stop_rgba(0, 1, .2, .2, .45); g.add_color_stop_rgba(1, 1, .2, .2, 0)
        c.set_source(g); c.move_to(x - 20, 590); c.line_to(x + sw - 260, 1350); c.line_to(x + sw + 260, 1350); c.line_to(x + 20, 590); c.close_path(); c.fill()


def lapel(c):
    """Close-up of a black suit lapel with a small silver K pin."""
    gradient(c, 0, 0, 2400, 1350, "2b2d35", "16171c")
    poly(c, ((1000, 0), (1400, 0), (1300, 1350), (700, 1350)), "f2f2f2")                    # shirt
    poly(c, ((1250, 0), (1400, 0), (1360, 300), (1240, 520)), "9a1c2a")                      # tie
    poly(c, ((400, 0), (1000, 0), (1150, 600), (900, 1350), (300, 1350)), "1d1e23")        # left lapel
    poly(c, ((1400, 0), (2100, 0), (2200, 1350), (1500, 1350), (1600, 600)), "1d1e23")
    line(c, ((1000, 0), (1150, 600), (900, 1350)), "34363e", 6)
    oval(c, 1830, 560, 80, 80, "d7dae0"); oval(c, 1830, 560, 66, 66, "b9bec8")
    label(c, "K", 1830, 568, 80, "3a3d45")
    halo(c, 1800, 530, 60, 40, "ffffff", .5)


def news(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    SCR = (380, 250, 1640, 560)
    kind = {"anchor_hoodie": "hoodie", "kane_tv": "kane", "tyler_tv": "tyler", "tyler_fame": "tyler", "titan_news": "titan",
            "k_pin_now": "kane"}.get(a, "hoodie")
    if a == "reward":
        n = "$5,000,000" if p < .5 else "$10,000,000"
        kind = "reward:" + n
    tv_screen(c, *SCR, kind, t)
    if a in ("anchor_hoodie", "titan_news", "reward"):
        ax = 1750 if a == "reward" else 1200
        rig = act(k, "ANCHOR", ax, 960, talk(k, 1, "neutral", .5) if k.shot.dialogue else idle(k, -1, "neutral"))
        k.rigs["NEWS"] = rig
        poly(c, ((ax - 380, 1120), (ax + 380, 1120), (ax + 320, 920), (ax - 320, 920)), "e8e8f2")
        box(c, ax - 320, 900, 640, 40, "c63c3c", 6); label(c, "CITY 7 NEWS", ax, 1030, 46, "2a2d55")
    elif a == "kane_tv":
        act(k, "KANE", 1200, F, talk(k, 1, "smile", .5))
        box(c, 1070, F - 190, 260, 190, "24252b", 10); label(c, "K", 1200, F - 100, 70, "d7dae0")
    elif a in ("tyler_tv", "tyler_fame"):
        act(k, "TYLER", 1250, F, talk(k, -1, "happy", .7) if a == "tyler_tv" else A.merge(idle(k, 1, "laugh"), reach={"r": (.36, -.66)}))
        for j, x in enumerate((900, 1600, 1750)):
            line(c, ((x, F - 360 + 20 * j), (1250 + (x - 1250) * .4, F - 330)), "2a2d35", 10)
            oval(c, 1250 + (x - 1250) * .4, F - 330, 22, 22, "2a2d35")
        if a == "tyler_fame":
            r = k.rigs["TYLER"]
            hx, hy = r["hands"]["r"]
            box(c, hx - 80, hy - 20, 160, 30, "c9a46a", 4); label(c, "PIZZA", hx, hy - 6, 18, "c63c3c")
            NM.flashes(k, n=10, y0=300, y1=900)
    elif a == "k_pin_now":
        gradient(c, 0, 0, 2400, 1350, "2b2d35", "1a1b21")
        lapel(c)


def mall(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    students(k, (300, 600, 1700, 2000), look=1 if a == "mall_wide" else None, mood="shock" if a != "mall_wide" else "walk", seed=8)
    held_y = F - 1.12 * HEIGHT["BEN"] - 6

    def car(y, swing=0.):
        S.elevator(c, y, swing)
        for j, (dx, col) in enumerate(((-60, "9c7b6a"), (60, "688958"))):
            extra(k, f"P{j}", col, 1200 + dx, y - 22, A.merge(A.hands_on_head(t + j, 1, "shock")), h=280, hair=("long", "cap")[j])
        c.set_source_rgba(.85, .93, .98, .35); c.rectangle(1062, y - 318, 276, 306); c.fill()
    if a == "mall_wide":
        car(330)
        line(c, ((1200, 0), (1200, 0)), "2a2d35", 4)
        return
    if a == "elevator_fall":
        q = seg(p, .15, .6)
        y = 330 + (held_y - 330) * (q * q)
        car(y, .03 * math.sin(t * 20) * (q < 1))
        line(c, ((1200, 0), (1200, 60)), "2a2d35", 4)
        if q < 1:
            for j in range(3):
                line(c, ((1200 + 30 * j - 30, y - 360), (1200 + 30 * j - 30, y - 460)), "ffffff", 4)
        else:
            SB.impact(c, 1200, y + 10, 80, "ffffff")
            streak(k, 600, 1200, y + 380, 1 - seg(p, .6, .8))
    else:
        car(held_y)
        act(k, "BEN", 1200, F, A.merge(idle(k, 1, "angry"), look=(0, -.9), hood=True,
                                       reach={"l": (-.10, -1.12), "r": (.10, -1.12)}))
        label(c, "DAY 4", 2150, 220, 60, "2a2d35")


def parade(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    if a == "beam_drop":
        q = seg(p, .2, .55)
        line(c, ((1100, 164), (1100, 420 + 300 * q * q)), "2a2d35", 4)
        if q < 1:
            box(c, 850, 420 + 520 * q * q, 500, 50, "c0453b", 6)
        else:
            streak(k, 400, 1200, 1000, 1 - seg(p, .55, .75))
            paperclip(c, 1700, 830, .9)
            for j in range(6):
                oval(c, 1700 + j * 40 - 100, 780 - 60 * math.sin(seg(p, .55, .8) * math.pi), 20, 30, "e8f6ff")
        far_crowd(k, 1040, mood="shock" if p > .2 else "cheer")
        label(c, "DAY 9", 2150, 120, 60, "2a2d35")
    elif a == "beam_river":
        paperclip(c, 1500, 830, 1.2)
        far_crowd(k, 1080, mood="shock")
    elif a == "maya_mud":
        for j in range(8):
            oval(c, 900 + j * 90, F + 10, 80, 18, "6f5a40")
        act(k, "MAYA", 1250, F, A.merge(A.crouch(-1, "shock"), look=(-.6, .6)))
    elif a == "patch_ins":
        gradient(c, 0, 0, 2400, 1350, "7a6248", "5a4632")
        poly(c, ((900, 760), (1450, 700), (1520, 1180), (950, 1240), (860, 1000)), NAVY)
        for j in range(12):
            line(c, ((900 + j * 50, 760 - j * 5), (890 + j * 50, 740 - j * 5)), "1f3e78", 4)
        heart_shape(c, 1190, 960, 120)
        for j in range(20):
            oval(c, 800 + j * 45, 1240 + 20 * math.sin(j), 30, 12, "4a3a28")


def far_crowd(k, floor, mood="cheer"):
    c = k.c
    c.save(); c.translate(1200, floor); c.scale(.5, .5); c.translate(-1200, -floor)
    NM.teen_crowd(c, -1000, 3400, floor, rows=2, seed=9, tod="day", mood=mood, t=k.t)
    c.restore()


def paperclip(c, x, y, s):
    """Steel I-beam folded into a U, half under water."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(-230, -10); c.line_to(170, -10); c.curve_to(260, -10, 260, 90, 170, 90); c.line_to(-180, 90)
    c.set_source_rgb(*I.C("8e2f28")); c.set_line_width(54); c.stroke_preserve()
    c.set_source_rgb(*I.C("c0453b")); c.set_line_width(36); c.stroke()
    c.restore()
    box(c, x - 330 * s, y + 40 * s, 660 * s, 90 * s, "6fa9c9", 0)                      # water covers the lower half
    for j in range(5):
        line(c, ((x - 300 * s + j * 130 * s, y + 46 * s), (x - 240 * s + j * 130 * s, y + 46 * s)), "a7d2ea", 4)


def maya_room(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    S.corkboard_strings(c)
    if a == "maya_pin2":
        q = seg(p, .3, .6)
        box(c, 760, 560, 90, 70, NAVY, 6); heart_shape(c, 805, 595, 16)
    act(k, "MAYA", 900, F, A.merge(talk(k, -1, "angry", .5) if k.shot.dialogue else idle(k, -1, "neutral"),
                                   look=(-.8, -.4), reach={"r": (-.40, -1.0)}))
    oval(c, k.rigs["MAYA"]["hands"]["r"][0], k.rigs["MAYA"]["hands"]["r"][1] - 10, 8, 8, "d83b3b")


def lab(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    if a == "drone_factory":
        for j in range(10):
            x = (300 + j * 220 + 120 * t) % 2600 - 100
            drone(c, x, 860 - 30 * (j % 2), .7, blink=t + j * .2)
        box(c, 0, 900, 2400, 40, "3a3f4c", 0)
        return
    S.test_machine(c, 1200, F, glow=1 if a == "tyler_machine" else 0)
    for sx in (-1, 1):
        line(c, ((1200 + sx * 260, F - 420), (1200 + sx * 90, F - 360)), "e3a92e", 10)       # straps
    rig = act(k, "TYLER", 1200, F, A.merge(idle(k, 1, "cry" if a == "tyler_machine" else "scared"), look=(0, -.6),
                                           reach={"l": (-.20, -1.06), "r": (.20, -1.06)}, lean=.01 * math.sin(t * 20)))
    fy = F - HEIGHT["TYLER"] * 1.06 - 300
    box(c, 1080, fy, 240, 300, "eef2f6", 14); box(c, 1080, fy + 100, 240, 6, "c3cad3", 0)          # the fridge he can't lift
    box(c, 1280, fy + 20, 12, 60, "9aa1ae", 4); box(c, 1280, fy + 130, 12, 90, "9aa1ae", 4)
    label(c, "0 kg", 1200, F - 760, 1 and 40, "ff5a5a")
    act(k, "KANE", 1700 if a == "tyler_machine" else 1450, F, talk(k, -1, "neutral", .4) if a == "kane_real" else
        A.merge(A.arms_crossed(-1, "neutral"), look=(-.8, -.2)))
    act(k, "GUARD", 2000, F, A.merge(A.arms_crossed(-1, "neutral"), look=(-.8, -.1)))


def bridge(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    if a in ("car_falls", "car_falls_tease"):
        q = seg(p, .1, .7)
        if q < .45:
            x = 300 + 700 * (q / .45); y = 520; ang = 0
        else:
            r = (q - .45) / .55
            x = 1000 + 250 * r; y = 520 + 420 * r * r; ang = 1.1 * r
        c.save(); c.translate(x, y); c.rotate(ang)
        SEDAN.draw(c, 0, 0, PPM * .7, 1, dict(colour="red", wheel_angle=t * 5))
        c.restore()
        rail_front(c, broken=q > .45)
        if q >= 1:
            splash(c, 1250, 900, seg(p, .7, .95))
    elif a == "kid_pulls":
        q = ease(seg(p, .1, .9))
        cx, cy, ang = 900 + 300 * q, 1000 - 60 * q, -.30 + .25 * q
        c.save(); c.translate(cx, cy); c.rotate(ang)
        SEDAN.draw(c, 0, 0, PPM * .7, 1, dict(colour="red"))
        oval(c, 40, -230, 34, 34, "1b1820"); oval(c, 50, -236, 9, 11, "ffffff"); oval(c, 62, -236, 9, 11, "ffffff")   # Dad's head in the window
        c.restore()
        box(c, 1350, 1000, 1100, 400, "7f9070", 0)                         # near bank
        bump = (cx + math.cos(ang) * 410, cy + math.sin(ang) * 410 - 60)
        splash(c, cx - 100, 1000, .6 + .4 * math.sin(t * 3) ** 2)
        bx = 1520
        act(k, "BEN", bx, 1000, A.merge(idle(k, -1, "angry"), look=(-.9, .3), lean=.08,
                                         reach={"r": IT_reach(bx, 1000, HEIGHT["BEN"] * .6, bump)}), scale=.6)


def rail_front(c, broken=False):
    for x in list(range(0, 1000, 60)) + list(range(1400, 2400, 60)):
        line(c, ((x, 470), (x, 520)), "6e655c", 6)
    line(c, ((0, 470), (1000, 470)), "6e655c", 8); line(c, ((1400, 470), (2400, 470)), "6e655c", 8)
    if not broken:
        line(c, ((1000, 470), (1400, 470)), "6e655c", 8)


def splash(c, x, y, a):
    """Water splash: crown of droplets + white foam."""
    if a <= 0:
        return
    for j in range(9):
        ang = math.pi * (1.1 + .8 * j / 8)
        r = 140 * a
        oval(c, x + math.cos(ang) * r, y + math.sin(ang) * r * 1.3, 16 * (1 - .4 * abs(j - 4) / 4), 26, "e8f6ff")
    poly(c, ((x - 160 * a, y), (x - 90 * a, y - 110 * a), (x - 30 * a, y - 40 * a), (x, y - 150 * a), (x + 40 * a, y - 50 * a),
             (x + 100 * a, y - 120 * a), (x + 160 * a, y)), "d9eef8")
    oval(c, x, y, 190 * a, 26, "f2fbff")


def porch(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    sep = a in ("suits_door", "cage", "k_pin_old")
    if a in ("suits_door", "cage"):
        act(k, "MOM", 1150, F, A.merge(idle(k, 1, "scared"), look=(.8, -.1), reach={"l": (.18, -.55), "r": (.30, -.50)}))
        act(k, "BEN", 1260, F, A.merge(idle(k, 1, "scared"), look=(.8, -.2)), scale=.6)
        act(k, "KANE", 1520, F, A.merge(idle(k, -1, "smile"), look=(-.8, -.1), reach={"r": (-.36, -.62)}))
        r = k.rigs["KANE"]; hx, hy = r["hands"]["r"]
        SB.paper(c, hx - 40, hy - 20, 140, 180, ["CONTRACT", "", "property of", "Kane Labs"], size=14)
        act(k, "GUARD", 1850, F, A.merge(A.arms_crossed(-1, "neutral"), look=(-.8, -.1)))
        cx = 1760
        box(c, cx - 140, F - 300, 280, 300, "3a3d45", 8)
        for j in range(8):
            line(c, ((cx - 120 + j * 34, F - 290), (cx - 120 + j * 34, F - 10)), "9aa1ae", 6)
    elif a == "k_pin_old":
        lapel(c)
    elif a == "cousins":
        S_picnic(c, 1250)
        top = F - .76 * PPM
        hx, hy = 1250 - 40 * ease(seg(p, .2, .7)), top - 90
        act(k, "TYLER", 1480, F, A.merge(idle(k, -1, "laugh"), lean=-.08, reach={"r": IT_reach(1480, F, HEIGHT["TYLER"], (hx + 10, hy)), "l": (-.30, -.52)}))
        extra(k, "COUSIN", "f2a65a", 1080, F, A.merge(idle(k, 1, "happy"), reach={"r": IT_reach(1080, F, 280, (hx - 10, hy), 280)}),
              hair="curly", h=280)
        extra(k, "COUSIN2", "8fc7e8", 880, F, A.merge(I.laugh_bounce(t + .3), look=(.6, 0)), hair="buns" if False else "braids", h=250)
        oval(c, hx, hy, 22, 20, "1b1820")
    elif a == "barbecue":
        gx = 720
        box(c, gx - 110, F - 300, 220, 200, "2a2d35", 30); box(c, gx - 130, F - 320, 260, 30, "4a4d55", 8)
        for sx in (-1, 1):
            line(c, ((gx + sx * 70, F - 110), (gx + sx * 100, F)), "2a2d35", 10)
        for j in range(4):
            box(c, gx - 90 + j * 48, F - 336, 36, 14, "8a3f2a", 6)                              # burgers
        for j in range(3):
            oval(c, gx - 40 + j * 40, F - 380 - 40 * ((t + j * .3) % 1), 18, 14, "cfcfcf")
        act(k, "DAD", 1000, F, A.merge(talk(k, -1, "happy", .9), reach={"l": (-.50, -.90), "r": (.50, -.90)}))
        act(k, "MOM", 1300, F, A.merge(I.laugh_bounce(t), look=(-.6, 0)))
        act(k, "ROSIE", 1560, F, A.merge(idle(k, -1, "happy"), look=(-.8, -.1)))
        act(k, "BEN", 1820, F, A.merge(idle(k, -1, "blush"), look=(-.8, -.1)))
    if sep:
        sepia(c)


def S_picnic(c, x):
    from longform25.assetlib.nature import picnic_table as PT
    PT.draw(c, x, F, PPM, 1, {})


def sepia(c):
    c.set_source_rgba(.55, .42, .25, .35); c.set_operator(cairo.OPERATOR_OVER); c.paint()


# ------------------------------------------------------------------ stadium
def stadium(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    FAR_FLOOR = 1080
    if a in ("stadium_wide", "titan_tease", "titan_walks", "titan_red", "goalpost", "toward_band", "crowd_sees", "jump_arc",
             "titan_swing", "crowd_frozen", "arm_cube", "titan_sits"):
        gone = a in ("toward_band", "crowd_sees", "jump_arc", "titan_swing", "crowd_frozen", "arm_cube", "titan_sits") or (a == "goalpost" and p > .4)
        goalpost(c, 380, 900, FAR, gone=gone)
        band = []
        for j in range(14):
            band.append((1520 + (j % 7) * 60, 1030 + (j // 7) * 46, j == 3))
        mood_shock = a not in ("stadium_wide", "titan_walks")
        for x, y, rosie in band:
            if rosie:
                draw(c, "ROSIE", x, y, A.merge(idle(k, -1, "shock" if mood_shock else "happy")), scale=FAR * 1.1, shadow=False)
            else:
                extra(k, "BAND", "c63c3c", x, y, idle(k, -1, "shock" if mood_shock else "smile"), h=440 * FAR * 1.1)
        draw(c, "MAYA", 700, 1090, A.merge(idle(k, 1, "shock" if mood_shock else "neutral"), reach={"l": (.20, -.80), "r": (.30, -.80)}),
             scale=FAR * 1.1, shadow=False)
        if a == "titan_tease":
            c.set_source_rgba(0, 0, 0, .55); c.paint()
            titan(k, 1200, FAR_FLOOR, FAR, eyes="ff3b3b", pod_tyler=False)
            c.set_source_rgba(0, 0, 0, .55); c.paint()
            for ex in (-50, 50):
                halo(c, 1200 + ex * 30 * PPM * FAR / 1000, FAR_FLOOR - 940 * 30 * PPM * FAR / 1000, 40, 30, "ff3b3b", .9)
        elif a == "titan_walks":
            q = seg(p, 0, 1)
            titan(k, -300 + 1300 * q, FAR_FLOOR, FAR, step=t * .6)
        elif a in ("titan_red", "goalpost"):
            x = 1000 if a == "titan_red" else 700
            titan(k, x, FAR_FLOOR, FAR, eyes="ff3b3b" if (a == "goalpost" or p > .3) else "5ad1ff", post=a == "goalpost" and p > .4)
            if a == "goalpost" and p > .35:
                SB.impact(c, 380, 880, 40, "ffffff")
        elif a == "toward_band":
            titan(k, 900 + 350 * p, FAR_FLOOR, FAR, eyes="ff3b3b", step=t * .6, post=True)
        elif a in ("crowd_sees",):
            titan(k, 1250, FAR_FLOOR, FAR, eyes="ff3b3b", post=True)
            NM.flashes(k, n=16, y0=170, y1=600)
        elif a == "jump_arc":
            titan(k, 1300, FAR_FLOOR, FAR, eyes="ff3b3b", post=True)
        elif a in ("titan_swing", "crowd_frozen"):
            bh = HEIGHT["BEN"] * FAR * 1.1
            q = ease(seg(p, .2, .85)) if a == "titan_swing" else 1.
            titan(k, 1380, FAR_FLOOR, FAR, eyes="ff3b3b", fist_to=(1000, FAR_FLOOR - 1.18 * bh - 30), reach=q, crouch=.6 * q)
            draw(c, "BEN", 1000, FAR_FLOOR, A.merge(idle(k, 1, "angry"), reach={"r": (.05, -1.15)} if q > .9 else {}),
                 scale=FAR * 1.1, heart="hole")
            if a == "crowd_frozen":
                halo(c, 1000, FAR_FLOOR - bh, 90, 90, "9fd0ff", .35)
        elif a in ("arm_cube", "titan_sits"):
            titan(k, 1300, FAR_FLOOR, FAR, eyes="5ad1ff" if a == "titan_sits" else "ff3b3b", arm_cube=True,
                  sit=ease(seg(p, .2, .8)) if a == "titan_sits" else 0, pod_tyler=False)
            draw(c, "BEN", 900, 1080, A.merge(idle(k, 1, "smile"), look=(.6, -.6)), scale=FAR * 1.1, heart="hole")
            draw(c, "TYLER", 830, 1080, A.merge(idle(k, 1, "shock"), look=(.6, -.6)), scale=FAR * 1.1)
            halo(c, 870, 1040, 90, 70, "9fd0ff", .25)
        else:                                                           # stadium_wide
            NM.flashes(k, n=10, y0=170, y1=600)
    elif a == "band_rosie":
        for j, x in enumerate((900, 1100, 1600, 1800)):
            extra(k, f"B{j}", ("c63c3c", "b8322f", "c63c3c", "a92e2b")[j], x, F, A.merge(idle(k, 1, ("smile", "happy", "neutral", "smile")[j]),
                  reach={"l": (.2, -.62), "r": (.32, -.62)}), hair=("cap", "long", "curly", "braids")[j], h=(430, 410, 445, 420)[j])
        rig = act(k, "ROSIE", 1350, F, A.merge(idle(k, 1, "happy"), reach={"l": (.18, -.62 - .06 * abs(math.sin(t * 8))), "r": (.36, -.62 - .06 * abs(math.cos(t * 8)))}))
        drum(c, rig)
    elif a == "maya_field":
        rig = act(k, "MAYA", 950, F, A.merge(idle(k, 1, "neutral"), look=(.8, -.5), reach={"l": (.26, -.86), "r": (.34, -.84)}))
        camera_prop(c, rig)
    elif a == "pod_tyler":
        S_chest(c)
        box(c, 1330, 760, 240, 60, "2a2d35", 12); box(c, 1530, 560, 50, 260, "2a2d35", 12)      # pilot seat
        act(k, "TYLER", 1440, 960, K.seated_pose((1440, 760), 960, HEIGHT["TYLER"], A.merge(A.plead(t, 1), emo="scared")))
        pod_hatch(c, 0)
    elif a in ("land_crack", "catch_fist"):
        if a == "land_crack":
            q = seg(p, 0, .25)
            y = F - 600 * (1 - q)
            crack(c, 1200, F + 10, seg(p, .2, .5))
            act(k, "BEN", 1200, y, A.merge(A.crouch(1, "angry") if q >= 1 else idle(k, 1, "angry")), heart="hole")
            if .2 < p < .45:
                SB.impact(c, 1200, F, 120, "ffffff")
        else:
            crack(c, 1200, F + 10, 1.)
            q = ease(seg(p, 0, .3))
            fy = -500 + 900 * q
            act(k, "BEN", 1200, F, A.merge(idle(k, 1, "angry"), look=(0, -.9), lean=.02,
                                           reach={"r": (.10, -1.15)}), heart="hole")
            fist(c, 1250, fy)
            if q >= 1 and p < .55:
                SB.impact(c, 1220, 640, 140, "ffffff")
    elif a in ("pod_open", "tyler_you", "sorry_long"):
        S_chest(c)
        box(c, 1330, 760, 240, 60, "2a2d35", 12); box(c, 1530, 560, 50, 260, "2a2d35", 12)
        q = ease(seg(p, .15, .45)) if a == "pod_open" else 1
        lift = ease(seg(p, .5, .9)) if a == "pod_open" else 1
        pod_hatch(c, q) if lift <= 0 else None
        bx = 900
        if lift <= 0:
            act(k, "TYLER", 1440, 960, K.seated_pose((1440, 760), 960, HEIGHT["TYLER"], A.merge(A.plead(t, 1), emo="scared")))
            act(k, "BEN", bx, 1000, A.merge(idle(k, 1, "neutral"), look=(.8, -.2), reach={"r": (.55, -.80) if q > .1 else (.30, -.62)}))
        else:
            tx = 1440 - 300 * lift
            tfloor = 960 - 140 * lift
            tyl = act(k, "TYLER", tx, tfloor, A.merge(talk(k, -1, "shock", .6) if a == "tyler_you" else idle(k, -1, "shock"),
                                                      look=(-.8, -.1), reach={"l": (-.10, -.40), "r": (.10, -.40)}))
            cx, cy = tyl["collar"]
            act(k, "BEN", bx, 1000, A.merge(talk(k, 1, "smile", .3) if a == "sorry_long" else idle(k, 1, "neutral"), look=(.8, -.2),
                                            reach={"r": IT_reach(bx, 1000, HEIGHT["BEN"], (cx - 10, cy + 6))}))
            pod_hatch(c, 1)

def pod_hatch(c, q):
    """Glass hatch hinged on the pod's right edge; q=0 closed, 1 swung open (seen edge-on)."""
    c.save(); c.translate(1820, 640); c.scale(1 - .85 * q, 1)
    c.set_source_rgba(.85, .94, 1, .38); c.arc(-370, 0, 370, 0, math.tau); c.fill()
    c.set_source_rgba(1, 1, 1, .8); c.set_line_width(8); c.arc(-370, 0, 370, 0, math.tau); c.stroke()
    c.restore()
    line(c, ((1240 + 200 * q, 470), (1330 + 200 * q, 410)), "ffffff", 10)


def S_chest(c, hatch=0.):
    gradient(c, 0, 0, 2400, 1350, "6a7284", "4a5160")
    for x in range(150, 2400, 300):
        for y in (200, 1180):
            oval(c, x, y, 16, 16, "3a404d")
    box(c, 0, 150, 2400, 26, "e3a92e", 0)
    box(c, 0, 1000, 2400, 350, "565e6e", 0); box(c, 0, 1000, 2400, 16, "e3a92e", 0)       # ledge Ben stands on
    oval(c, 1450, 640, 400, 400, "3a404d")
    oval(c, 1450, 640, 370, 370, "a9c4d4")


def fist(c, x, y):
    box(c, x - 330, y - 900, 260, 700, "4a5160", 40)              # forearm into the top of frame
    box(c, x - 420, y - 260, 440, 320, "3a404d", 60)
    for j in range(4):
        box(c, x - 400 + j * 105, y - 40, 95, 120, "3a404d", 40)
        line(c, ((x - 400 + j * 105, y + 10), (x - 310 + j * 105, y + 10)), "5a6273", 4)


def crack(c, x, y, a):
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(1, .22)
    c.new_path(); c.arc(0, 0, 420 * a, 0, math.tau)
    c.set_source_rgba(.2, .14, .08, .5); c.set_line_width(14); c.stroke()
    for j in range(12):
        ang = j / 12 * math.tau
        c.move_to(0, 0); c.line_to(420 * a * math.cos(ang), 420 * a * math.sin(ang))
    c.set_source_rgba(.2, .14, .08, .45); c.set_line_width(8); c.stroke()
    c.restore()


def drum(c, rig):
    (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
    x, y = (lx + rx) / 2, max(ly, ry) + 70
    cx, cy = rig["collar"]
    line(c, ((cx - 30, cy), (x - 60, y - 20)), "f2f2f2", 6); line(c, ((cx + 30, cy), (x + 60, y - 20)), "f2f2f2", 6)
    box(c, x - 80, y - 30, 160, 110, "fbfbf6", 20); box(c, x - 80, y - 30, 160, 20, "c63c3c", 8)
    for hx, hy in ((lx, ly), (rx, ry)):
        line(c, ((hx, hy), (hx + 20, hy + 70)), "e8d2a8", 6)


def camera_prop(c, rig):
    (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
    x, y = (lx + rx) / 2, min(ly, ry)
    box(c, x - 60, y - 50, 130, 85, "2a2d35", 12); oval(c, x + 75, y - 8, 30, 30, "4a5160"); oval(c, x + 75, y - 8, 18, 18, "6fa9c9")
    oval(c, x - 30, y - 30, 8, 8, "ff3b3b")


def stands(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    NM.stands_people(k, mood="shock" if a not in ("top_row",) else "cheer", seed=21, floor=980, sc=.78)
    floor = 760
    coat = a in ("top_row", "wrist_go", "mom_go") or (a == "coat_off" and p < .4)
    hood = a in ("top_row", "wrist_go", "mom_go", "coat_off", "hole_ins2") or (a == "hood_down" and p < .5)
    if a == "jump_air":
        q = seg(p, .05, .9)
        x, y = NM.bez((1000, floor), (2500, floor + 500), 420, q)
        streak(k, x - 420, x - 60, y - 60, .7)
        act(k, "BEN", x, y, A.merge(A.crouch(1, "angry"), look=(.9, .3)))
        return
    if a == "hole_ins2":
        gradient(c, 0, 0, 2400, 1350, "2f6fc4", "2563ad")
        HC.sleeve_heart(c, {"collar": (1650, 300), "hands": {"l": (900, 1300)}}, 6000, "hole")
        return
    bx = 1250
    pose = idle(k, -1, "angry" if a in ("coat_off", "hood_down") else "neutral", look=(-.2, .3))
    if a == "hood_down":
        q = seg(p, .3, .55)
        pose = A.merge(pose, reach={"l": (-.10, -1.05 + .2 * q), "r": (.10, -1.05 + .2 * q)}, look=(0, 0))
    if a == "coat_off" and p >= .4:
        q = seg(p, .4, .8)
        oval(c, bx + 300 + 400 * q, floor - 400 - 200 * math.sin(q * math.pi), 90, 60, "f2c94c")
    act(k, "BEN", bx, floor, A.merge(pose, coat="rain" if coat else None, hood=hood), heart="hole")
    if a in ("top_row", "wrist_go", "mom_go"):
        brig = k.rigs["BEN"]
        wx, wy = brig["hands"]["l"]
        grip = a != "mom_go" and not (a == "wrist_go" and p > .55)
        act(k, "MOM", 1000, floor, A.merge(talk(k, 1, "cry", .4) if a == "mom_go" else idle(k, 1, "scared"), look=(.8, -.2),
                                           reach={"r": IT_reach(1000, floor, HEIGHT["MOM"], (wx - 6, wy))} if grip else {}))


def vip(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    NM.stands_people(k, mood="cheer", seed=31, floor=760, sc=.5)
    c.set_source_rgba(.07, .09, .2, .55); c.rectangle(0, 0, 2400, 800); c.fill()
    if a == "arrest":
        rig = act(k, "KANE", 1200, F, A.merge(idle(k, 1, "angry"), look=(-.6, .2), reach={"l": (-.05, -.62), "r": (.05, -.62)}))
        (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
        for hx, hy in ((lx, ly), (rx, ry)):
            c.save(); c.new_path(); c.arc(hx, hy, 16, 0, math.tau); c.set_source_rgb(*I.C("c9ccd3")); c.set_line_width(6); c.stroke(); c.restore()
        line(c, ((lx, ly), (rx, ry)), "c9ccd3", 4)
        for x, d, col, head in ((930, 1, "1f2d55", "1b1820"), (1470, -1, "243566", "1f1a22")):
            cop = extra(k, f"COP{x}", col, x, F, A.merge(idle(k, d, "neutral"), look=(.8 * d, -.1), reach={"r" if d > 0 else "l": (.42 * d, -.55)}),
                        hair="cap", h=470, head=head)
            cx, cy = cop["collar"]
            poly(c, ((cx + .05 * 470, cy + 30), (cx + .09 * 470, cy + 30), (cx + .07 * 470, cy + 58)), "e8b84a")       # badge
            label(c, "POLICE", cx, cy + 110, 20, "e6e9ff")
        return
    emo = {"kane_mic": "smile", "kane_smile": "smile", "got_you": "smile", "kane_caught": "shock"}[a]
    rig = act(k, "KANE", 1150, F, A.merge(talk(k, 1, emo, .5) if k.shot.dialogue else idle(k, 1, emo),
                                          look=(.8, .3), reach={"r": (.30, -.80)} if a == "kane_mic" else ({"r": (.30, -.62)} if a in ("kane_smile", "got_you") else {})))
    hx, hy = rig["hands"]["r"]
    if a == "kane_mic":
        box(c, hx - 10, hy - 60, 20, 70, "2a2d35", 6); oval(c, hx, hy - 66, 18, 18, "6a6f7c")
    elif a in ("kane_smile", "got_you"):
        box(c, hx - 30, hy - 30, 60, 50, "2a2d35", 8); oval(c, hx, hy - 6, 14, 14, "ff3b3b")       # remote with red button
    if a == "kane_caught":
        act(k, "GUARD", 1600, F, A.merge(idle(k, -1, "shock"), look=(-.8, -.1)))


def stadium_more(k):
    pass


def big_screen_paint(k):
    pass


LOC = {"street_rain": street, "street_day": street_day, "hallway": hallway, "gym": gym, "cafeteria": cafeteria, "kitchen": kitchen,
       "kitchen_night": kitchen, "bedroom": bedroom, "bedroom_night": bedroom, "city_night": city, "news": news, "mall": mall,
       "parade": parade, "maya_room": maya_room, "lab": lab, "bridge": bridge, "porch_day": porch, "stadium": None,
       "stands": stands, "vip": vip}


def stadium_router(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    if a == "big_screen":
        NM.stands_people(k, mood="shock", seed=41, floor=900, sc=.6)
        box(c, 700, 40, 1000, 560, "11152a", 12)
        box(c, 720, 60, 960, 520, "1d2448", 6)
        draw(c, "KANE", 1200, 560, A.merge(idle(k, 1, "smile"), reach={"r": (.30, -.62)}), scale=.9, shadow=False)
        oval(c, 1320, 330, 14, 14, "ff3b3b")
        if (t * 2) % 1 < .5:
            halo(c, 1320, 330, 60, 60, "ff3b3b", .6)
        box(c, 720, 60, 220, 50, "c63c3c", 6); label(c, "REPLAY", 830, 85, 30, "ffffff")
        return
    if a in ("maya_cam", "omar_runs"):
        if a == "maya_cam":
            rig = act(k, "MAYA", 1000, F, A.merge(idle(k, 1, "angry"), look=(.6, -.7), reach={"l": (.28, -.95), "r": (.36, -.93)}))
            camera_prop(c, rig)
            label(c, "REC", 1060, F - 640, 30, "ff3b3b")
        else:
            box(c, 1900, F - 560, 300, 560, "2a2f45", 8); box(c, 1930, F - 520, 240, 520, "3a4260", 6)
            box(c, 1880, F - 640, 340, 70, "ffd257", 8); label(c, "SCOREBOARD", 2050, F - 605, 30, "2a2533")
            x = 400 + 1350 * p
            rig = act(k, "OMAR", x, F, running(k, 1, 1.2, "angry", reach={"r": (.40, -.95)}))
            hx, hy = rig["hands"]["r"]
            box(c, hx - 22, hy - 44, 44, 54, "f2f2f2", 6); box(c, hx - 22, hy - 44, 44, 14, "2879dc", 4)
            halo(c, hx, hy - 20, 50, 50, "ffffff", .4)
        return
    stadium(k)


LOC["stadium"] = stadium_router


def play(c, shot, u, t, rigs):
    k = Ctx(c, shot, u, t, rigs)
    LOC[shot.stage](k)


CARDS = {"c02_n1_01": ("BEN", "17, 'the weakest kid'"), "c02_n8_01": ("OMAR", "best friend"),
         "c02_n13_02": ("MAYA", "school paper"), "c02_t1_01": ("TYLER", "arm-wrestling champ"),
         "c03_k1_01": ("VICTOR KANE", "Kane Robotics"), "c02_r1_01": ("ROSIE", "little sister, 14")}


def overlay(c, shot, u, t, camera):
    p = u / max(shot.duration, 1e-3)
    if shot.id in CARDS:
        NM.name_card(c, *CARDS[shot.id], p)
    a = shot.action
    if a in ("stadium_wide", "titan_walks", "titan_red", "goalpost", "toward_band", "crowd_sees", "jump_arc", "titan_swing",
             "crowd_frozen", "arm_cube", "titan_sits"):
        NM.live_bar(c, "LIVE • HOMECOMING")
    if a in ("anchor_hoodie", "titan_news", "reward", "kane_tv", "tyler_tv"):
        NM.live_bar(c, "LIVE • CITY 7")
    if a in ("tyler_machine",):
        NM.live_bar(c, "LIVE • CITY 7 • KANE LAB")
    if shot.id == "c02_n1_01" and p < .55:
        q = I.clamp(p * 6) * I.clamp((.55 - p) * 6)
        c.set_source_rgba(0, 0, 0, .55 * q); c.paint()
        NM.big_text(c, "3 WEEKS EARLIER", 960, 240, 80, "ffffff")
    if (shot.line["ch"] == "c06" and shot.stage in ("bridge", "porch_day")) or a == "little_rosie":
        c.set_source_rgba(.55, .42, .25, .42); c.paint()
        if a == "little_rosie":
            NM.big_text(c, "ROSIE, AGE 6", 960, 120, 52, "fff3d6")
        if shot.id.startswith("c06_n2"):
            NM.big_text(c, "11 YEARS AGO", 960, 120, 56, "fff3d6")
    if a == "car_falls_tease":
        c.set_source_rgba(.55, .42, .25, .35); c.paint()
    if a in ("drone_close", "drones", "drones_low"):
        c.set_source_rgba(.1, .05, .2, .1); c.paint()
    if a == "reward":
        pass


def move(cam, shot, u):
    p = u / max(shot.duration, 1e-3)
    a = shot.action
    follow = {"backpack": ("BEN", .55), "hired": ("MAYA", .8)}
    if a in follow:
        cam = dict(cam); cam["cx"] += walk_dx(shot.start / FPS + u, u, HEIGHT[follow[a][0]], follow[a][1])
    if a in ("truck_slide",) and .76 < p < .95:
        cam = CM.shake(cam, u, .8 * shot.duration, 22, .35)
    if a in ("ben_stops", "land_crack", "catch_fist", "elevator_fall", "goalpost"):
        cam = CM.shake(cam, u, .3 * shot.duration, 18, .35)
    if a in ("rosie_who", "hall_watch", "titan_red", "toward_band", "crowd_sees", "crowd_frozen", "jump_arc"):
        cam = CM.handheld(cam, u, 8)
    return cam
