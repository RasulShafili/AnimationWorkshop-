"""Line-locked picture beats for the Language film (all chapters). Each beat = (stage, camera, size, action, dialogue).
Every location is one painter that animates its people by time; the action string picks the variant."""
import math
import random

import cairo

import emotion as E
from lcast_l import A, I, K, PPM, HEIGHT, CAST, draw
import camera as CM
import lsets_l as S
from sets_kit import box, oval, poly, line, label, halo, gradient
from longform25.assetlib import interact as IT
from longform25.assetlib.animals import dog as DOG, whale as WHALE, cat as CAT
from longform25.assetlib.vehicles import fishing_boat as BOAT
from longform25.assetlib.street import harbor as HARBOR, bench as BENCH
from longform25.assetlib.home import sofa as SOFA, chair as CHAIR, bed as BED, dining_table as DTABLE
from longform25.assetlib.school import class_desk as CDESK, teacher_desk as TDESK, cafeteria_table as CAF
from longform25.assetlib.props import phone as PHONE, cup as CUP, backpack as BACKPACK

F = K.FLOOR
FPS = 30
PIER = 1020
LANG = {"c01_b1": "in Japanese", "c03_a1": "in French", "c05_g1": "in Italian", "c06_e1": "in Greek",
        "c03_d1": "in Dog", "c04_d1": "in Prairie Dog", "c08_w1": "in Whale", "c07_d1": "in Dog"}


# ------------------------------------------------------------------ registration
def beat(stage, x, y, z, act, size="medium", dlg=False):
    return stage, (x, y, z), size, act, dlg


def register(r):
    air = lambda x, y, z, a, s="full", d=False: beat("airport", x, y, z, a, s, d)
    kit = lambda x, y, z, a, s="full", d=False: beat("kitchen", x, y, z, a, s, d)
    cls = lambda x, y, z, a, s="full", d=False: beat("classroom_fr", x, y, z, a, s, d)
    liv = lambda x, y, z, a, s="full", d=False: beat("living", x, y, z, a, s, d)
    caf = lambda x, y, z, a, s="full", d=False: beat("cafeteria", x, y, z, a, s, d)
    yard = lambda x, y, z, a, s="full", d=False: beat("schoolyard", x, y, z, a, s, d)
    zoo = lambda x, y, z, a, s="full", d=False: beat("zoo", x, y, z, a, s, d)
    hos = lambda x, y, z, a, s="full", d=False: beat("hospital", x, y, z, a, s, d)
    fact = lambda a: beat("fact", 1200, 675, 1.0, a, "wide")
    std = lambda x, y, z, a, s="full", d=False: beat("studio", x, y, z, a, s, d)
    lab = lambda x, y, z, a, s="full", d=False: beat("lab", x, y, z, a, s, d)
    mall = lambda x, y, z, a, s="full", d=False: beat("mall", x, y, z, a, s, d)
    room = lambda x, y, z, a, s="full", d=False: beat("classroom", x, y, z, a, s, d)
    emb = lambda x, y, z, a, s="full", d=False: beat("embassy", x, y, z, a, s, d)
    stg = lambda x, y, z, a, s="full", d=False: beat("stage", x, y, z, a, s, d)
    por = lambda x, y, z, a, s="full", d=False: beat("porch", x, y, z, a, s, d)
    har = lambda x, y, z, a, s="wide", d=False: beat("harbor", x, y, z, a, s, d)
    ngt = lambda x, y, z, a, s="full", d=False: beat("bedroom_night", x, y, z, a, s, d)
    dusk = lambda x, y, z, a, s="full", d=False: beat("living_dusk", x, y, z, a, s, d)
    st = lambda x, y, z, a, s="full", d=False: beat("street", x, y, z, a, s, d)
    cuts = [
        # c01 hook: flash-forward, then the airport
        ("c01_n1", [har(1450, 800, 1.2, "flash_whale"), liv(1150, 860, 1.9, "flash_dog"),
                    air(1200, 650, 1.0, "scream_wide", "wide"), air(1530, 830, 2.2, "scream_close", "medium")],
         [("busiest", .2), ("airport", .4), ("and a woman", .7)]),
        ("c01_n2", [air(1520, 840, 2.0, "boy_gone", "medium"), air(1250, 690, 1.05, "walk_past", "wide")], [("four hundred", .45)]),
        ("c01_n3", [air(1130, 860, 2.6, "except_you", "mcu")], None),
        ("c01_b1", [air(1330, 800, 1.6, "answer", "medium", True)], None),
        ("c01_n4", [air(1330, 820, 1.7, "nod"), air(1500, 760, 1.25, "she_runs", "wide"),
                    air(2020, 860, 2.2, "pretzel", "medium")], [("she runs", .45), ("her son", .65)]),
        ("c01_n5", [air(860, 860, 2.2, "slushie", "medium")], None),
        ("c01_l1", [air(980, 820, 1.7, "leo_asks", "medium", True)], None),
        ("c01_b2", [air(1080, 830, 2.0, "since_always", "medium", True)], None),
        ("c01_n6", [air(1130, 860, 2.4, "ben_think", "mcu"), room(2000, 820, 1.8, "flash_leo"),
                    stg(1700, 800, 1.6, "flash_seat"), har(1450, 800, 1.2, "flash_whale")],
         [("and this year", .25), ("your family", .55), ("a whale's", .78)]),
        ("c01_n7", [air(1200, 650, 1.0, "freeze", "wide")], None),
        # c02 origin
        ("c02_n1", [yard(1150, 860, 2.0, "ben_intro", "medium"), kit(1200, 760, 1.25, "born")], [("and you were", .55)]),
        ("c02_n2", [fact("babies"), fact("babies_lose")], [("around ten", .5)]),
        ("c02_n3", [kit(1250, 760, 1.25, "baby_talk"), kit(1330, 820, 1.9, "dumplings", "medium")], [("mom dropped", .6)]),
        ("c02_n4", [kit(1200, 780, 1.4, "phase"), kit(1250, 760, 1.3, "twelve_years")], [("it's been", .6)]),
        # c03 fun
        ("c03_n1", [yard(1200, 760, 1.2, "cool_walk", "wide")], None),
        ("c03_n2", [cls(1150, 760, 1.3, "test_write"), cls(1100, 900, 2.5, "test_done", "medium"),
                    cls(1550, 860, 2.0, "dubois_check", "medium"), cls(1250, 800, 1.6, "dubois_asks")],
         [("you finish", .25), ("she checks", .55), ("then she asks", .78)]),
        ("c03_n3", [liv(1250, 800, 1.35, "bark_wide"), liv(1150, 900, 2.4, "listen", "medium")], [("you finally", .6)]),
        ("c03_d1", [liv(1100, 900, 2.3, "biscuit_says", "medium", True)], None),
        ("c03_n4", [liv(1450, 820, 1.7, "same_words")], None),
        ("c03_n5", [ngt(1250, 840, 1.4, "mia_sleep"), ngt(1150, 920, 1.8, "sleep_talk", "medium")], [("tonight", .45)]),
        ("c03_n6", [kit(1420, 930, 2.2, "cat_guilty", "medium")], None),
        ("c03_n7", [caf(1300, 760, 1.25, "amelie_arrives"), caf(1350, 840, 1.9, "whisper", "medium")], [("at lunch", .45)]),
        ("c03_a1", [caf(1380, 820, 2.0, "amelie_says", "medium", True)], None),
        ("c03_n7b", [caf(800, 830, 2.0, "milk_nose", "medium"), caf(1380, 830, 2.1, "less_cute", "medium")], [("she decides", .6)]),
        ("c03_n8", [yard(1250, 840, 1.6, "leo_letter"), yard(1500, 880, 3.0, "letter_insert", "close")], [("his grandma", .4)]),
        ("c03_n9", [yard(1250, 840, 1.7, "someday")], None),
        ("c03_b1", [yard(1150, 830, 1.9, "want_read", "medium", True)], None),
        ("c03_l1", [yard(1350, 830, 1.9, "read_myself", "medium", True)], None),
        ("c03_n10", [yard(1300, 840, 1.7, "zip")], None),
        # c04 bigger
        ("c04_n1", [zoo(1200, 800, 1.1, "zoo_wide", "wide"), zoo(1150, 930, 1.4, "dogs_call", "medium")], [("prairie dogs", .4)]),
        ("c04_d1", [zoo(1100, 930, 1.35, "dogs_say", "medium", True)], None),
        ("c04_n2", [zoo(1050, 960, 1.45, "wave_louder")], None),
        ("c04_n3", [liv(1100, 880, 1.6, "mia_practice")], None),
        ("c04_m1", [liv(900, 860, 2.1, "mia_says", "medium", True)], None),
        ("c04_n4", [liv(1100, 880, 1.6, "forty_times"), ngt(1300, 840, 1.6, "ben_sleep_moon")], [("you say it", .45)]),
        ("c04_n5", [st(1200, 700, 1.05, "bigger", "wide")], None),
        ("c04_n6", [hos(1150, 760, 1.2, "er_wide"), hos(1800, 860, 2.0, "thumb", "medium")], [("you're there", .65)]),
        ("c04_b1", [hos(1650, 820, 1.6, "allergic", "medium", True)], None),
        ("c04_n7", [hos(1150, 860, 1.9, "needle_down", "medium")], None),
        ("c04_n8", [std(1200, 760, 1.15, "news", "wide"), std(1300, 840, 1.9, "leo_films", "medium")], [("leo films", .55)]),
        ("c04_n9", [fact("languages"), lab(1250, 760, 1.25, "old_man")], [("scientists fly", .5)]),
        ("c04_n10", [lab(1250, 830, 1.8, "answer_old", "medium"), lab(1300, 820, 1.6, "everyone_cries")], [("he cries", .5)]),
        ("c04_n10b", [lab(1700, 830, 1.8, "writes", "medium")], None),
        ("c04_n11", [fact("followers")], None),
        ("c04_n12", [st(1250, 820, 1.6, "warning")], None),
        # c05 turn
        ("c05_n1", [mall(1200, 700, 1.05, "mall_wide", "wide"), mall(900, 820, 1.8, "live", "medium")], [("two million", .5)]),
        ("c05_n1b", [liv(1250, 840, 1.7, "leo_busy", "medium")], None),
        ("c05_n2", [mall(1500, 840, 1.6, "marco_whisper", "medium"), mall(900, 830, 2.0, "lean_mic", "medium")], [("you lean", .6)]),
        ("c05_b1", [mall(900, 820, 1.9, "ring_line", "medium", True)], None),
        ("c05_n3", [mall(1100, 700, 1.15, "chat_explodes", "wide"), mall(1900, 830, 2.0, "giulia_reads", "medium")], [("the woman", .55)]),
        ("c05_g1", [mall(1850, 820, 1.9, "giulia_says", "medium", True)], None),
        ("c05_n4", [mall(1600, 760, 1.3, "walks_out"), mall(1650, 860, 2.2, "marco_alone", "medium"), fact("views")],
         [("marco sits", .35), ("your clip", .7)]),
        ("c05_n5", [mall(900, 840, 2.3, "laugh_stop", "mcu")], None),
        # c06 cost
        ("c06_n1", [kit(1250, 800, 1.5, "video_call"), kit(1250, 820, 2.0, "take_phone", "medium")], [("so you take", .6)]),
        ("c06_e1", [kit(1150, 760, 2.6, "eleni_says", "medium", True)], None),
        ("c06_n2", [room(1300, 760, 1.15, "live_school", "wide")], None),
        ("c06_b1", [room(1450, 840, 1.9, "moving_line", "medium", True)], None),
        ("c06_n3", [room(1420, 780, 1.12, "kids_turn", "wide")], None),
        ("c06_l1", [room(1950, 820, 1.8, "leo_says", "medium", True)], None),
        ("c06_n4", [room(1800, 800, 1.5, "storm_out"), room(2050, 1000, 3.0, "letter_floor", "close")], [("the old letter", .4)]),
        ("c06_n5", [room(1450, 860, 2.3, "lie", "mcu")], None),
        ("c06_n6", [std(1200, 780, 1.2, "team")], None),
        ("c06_n6b", [caf(960, 780, 1.15, "lunch_alone"), caf(480, 860, 2.2, "alone_close", "medium")], [("leo sits", .35)]),
        ("c06_n7", [emb(1150, 760, 1.2, "embassy_wide"), kit(1250, 820, 1.7, "mia_costume")], [("it's the same", .5)]),
        ("c06_b2", [kit(1200, 820, 1.9, "next_time", "medium", True)], None),
        ("c06_n8", [stg(1300, 720, 1.1, "stage_wide", "wide"), stg(1550, 1010, 1.6, "empty_seat", "medium")], [("on stage", .35)]),
        ("c06_m1", [stg(1500, 760, 1.6, "mia_quiet", "medium", True)], None),
        ("c06_n9", [stg(1300, 1040, 1.6, "mom_photo", "medium"), emb(1150, 820, 1.9, "busy_reply", "medium")], [("you reply", .55)]),
        ("c06_n10", [por(1150, 760, 1.25, "dad_waits_wide", "wide")], None),
        ("c06_d2", [por(1250, 800, 1.8, "dad_says", "medium", True)], None),
        # c07 low point
        ("c07_n1", [fact("birthday"), por(1150, 820, 1.4, "porch_alone")], [("nobody comes", .55)]),
        ("c07_n2", [por(1150, 880, 2.0, "cake_close", "medium"), por(1700, 700, 1.4, "leo_boxes")], [("mia's door", .5)]),
        ("c07_n2b", [por(1000, 860, 2.2, "phone_buzz", "medium")], None),
        ("c07_n3", [por(1200, 860, 1.8, "biscuit_sits", "medium")], None),
        ("c07_d1", [por(1420, 860, 1.9, "biscuit_cake", "medium", True)], None),
        ("c07_n4", [por(1150, 880, 1.9, "give_cake", "medium"), por(1050, 960, 3.2, "letter_pocket", "close")], [("in your pocket", .45)]),
        # c08 climax
        ("c08_n1", [har(1350, 760, 1.05, "whale_arrive"), har(1500, 860, 1.3, "tide_out")], [("the tide", .5)]),
        ("c08_n2", [har(700, 760, 1.4, "pier_crowd"), har(800, 820, 1.7, "everyone_calls", "medium")], [("every news", .4)]),
        ("c08_n3", [fact("whale_song"), har(1250, 820, 1.9, "ear_boat", "medium")], [("you put your", .5)]),
        ("c08_w1", [har(1450, 800, 1.2, "whale_says", "wide", True)], None),
        ("c08_n4", [har(1300, 760, 1.4, "nets_plan"), beat("porch_day", 1750, 700, 1.4, "leo_boxes_day", "full")], [("only one", .6)]),
        ("c08_n5", [har(950, 820, 1.8, "mic_push", "medium")], None),
        ("c08_b1", [har(1050, 830, 2.0, "cameras_off", "medium", True)], None),
        ("c08_n6", [st(1200, 760, 1.2, "run_pier", "wide"), beat("porch_day", 1900, 800, 1.6, "leo_opens")], [("leo opens", .6)]),
        ("c08_b2", [beat("porch_day", 1800, 820, 1.8, "sorry", "medium", True)], None),
        ("c08_n7", [beat("porch_day", 1900, 820, 1.8, "leo_looks", "medium"), beat("porch_day", 1950, 860, 2.6, "keys", "close")], [("then he grabs", .6)]),
        ("c08_n8", [har(1300, 720, 1.1, "boat_nets"), har(1250, 760, 1.6, "bell_ring"), har(1300, 700, 1.2, "countdown")],
         [("you ring", .35), ("sixty", .7)]),
        ("c08_n8b", [har(1500, 760, 1.4, "calf_scared"), har(1150, 800, 1.9, "sing_calf", "medium")], [("so you lean", .4)]),
        ("c08_n9", [har(1500, 760, 1.4, "calf_turns"), har(1300, 700, 1.05, "mother_sings")], [("and her mother", .55)]),
        ("c08_n10", [har(700, 760, 1.3, "cheer"), har(1300, 760, 1.6, "boat_quiet")], [("no camera", .5)]),
        ("c08_b3", [har(1300, 760, 1.9, "thank_you", "medium", True)], None),
        ("c08_l1", [har(1330, 760, 1.9, "idiot", "medium", True)], None),
        # c09 resolution
        ("c09_n1", [dusk(1200, 760, 1.2, "now")], None),
        ("c09_n2", [har(1300, 760, 1.4, "proposal"), har(1300, 800, 2.0, "yes", "medium")], [("she said", .6)]),
        ("c09_n3", [liv(1150, 780, 1.3, "home_show")], None),
        ("c09_m1", [liv(900, 830, 1.9, "moon_again", "medium", True)], None),
        ("c09_n4", [liv(1250, 800, 1.5, "biscuit_again")], None),
        ("c09_n4b", [caf(1250, 800, 1.6, "amelie_whisper2"), caf(900, 830, 2.1, "ben_smiles", "medium")], [("you understand", .5)]),
        ("c09_n4c", [liv(1100, 830, 1.6, "moon_swahili")], None),
        ("c09_n5", [kit(1250, 840, 2.0, "delete_channel", "medium"), yard(1200, 760, 1.2, "weekends", "wide")], [("the translator", .45)]),
        ("c09_n6", [kit(1250, 780, 1.3, "eleni_here"), kit(1150, 830, 1.9, "give_letter", "medium")], [("you gave", .6)]),
        ("c09_n7", [dusk(1200, 800, 1.5, "lessons"), dusk(1150, 830, 1.9, "reads_aloud", "medium")], [("five months", .55)]),
        ("c09_l1", [dusk(1150, 820, 1.9, "home_line", "medium", True)], None),
        # c10 mirror
        ("c10_n1", [air(1200, 650, 1.0, "year_later", "wide"), air(1600, 860, 2.2, "girl_cries", "medium")], [("a little girl", .4)]),
        ("c10_n2", [air(1300, 860, 1.8, "leo_answers", "medium"), air(1400, 860, 2.0, "girl_smiles", "medium")], [("she understands", .6)]),
        ("c10_n2b", [air(1230, 860, 1.6, "ben_listens", "medium")], None),
        ("c10_n3", [air(1000, 860, 2.5, "ending", "mcu"), air(1200, 650, 1.0, "end_wide", "wide")], [("every language", .5)]),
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


def mouth_of(k, who):
    from lcore_l import speaking
    sh = k.shot
    if sh.dialogue and sh.line["who"] == who:
        return speaking(sh, k.t)
    return None


def act(k, who, x, floor, pose, scale=1, emo=None, shadow=True):
    p = dict(pose)
    if emo:
        p["emo"] = emo
    blink = E.blink_track(k.t, len(who) * 7 + int(x) % 5)
    p["blink"] = max(p.get("blink", 0), blink)
    m = mouth_of(k, who)
    if m is not None:
        p["mouth"] = m
    elif "mouth" not in p or k.shot.dialogue:
        p["mouth"] = p.get("mouth", 0) if not k.shot.dialogue else 0
    if who == "LEO" and not p.get("sit"):
        worn_backpack(k.c, x, floor, HEIGHT["LEO"] * scale, p)
    rig = draw(k.c, who, x, floor, p, scale=scale, shadow=shadow)
    k.rigs[who] = rig
    return rig


def worn_backpack(c, x, floor, h, p):
    """Leo's orange backpack, drawn behind the body on the back side (he always wears it)."""
    yaw = p.get("motion_yaw", 0)
    d = 1 if math.sin(yaw) >= 0 else -1
    side = abs(math.sin(yaw))
    if side < .15:
        return
    bx = x - d * (.13 + .03 * side) * h
    top = floor - .74 * h + p.get("bob", 0)
    box(c, bx - .085 * h, top, .17 * h, .27 * h, "d9672f", .05 * h)
    box(c, bx - .07 * h, top + .14 * h, .14 * h, .10 * h, "b8521f", .03 * h)


def idle(k, d, emo="neutral", **over):
    """Standing idle with breathing sway so nobody is ever frozen."""
    s = math.sin(k.t * 1.7 + d)
    base = A.merge(A.offer(d), emo=emo, reach={}, mouth=0, lean=.012 * s * d)
    base["bob"] = -1.5 * abs(math.sin(k.t * 1.1))
    return A.merge(base, **over)


def talk(k, d, emo="smile", energy=.5, **over):
    return A.merge(A.talk(k.t, d, energy), emo=emo, **over)


def walking(k, d, speed=.9, emo="neutral"):
    pose = I.walk(k.t, speed, facing=d)
    sw = .035 * math.sin(k.t * 10 * speed) * d
    return A.merge(pose, emo=emo, reach={"l": (-.21 + sw, -.34), "r": (.21 - sw, -.34)})


def walk_x(k, who, x0, d, speed=.9, scale=1):
    pose = I.walk(k.t, speed, facing=d)
    return x0 + d * HEIGHT[who] * scale * pose.get("travel", 0) * .0 + d * 150 * speed * k.u


def hm(who):
    return HEIGHT[who] / PPM


def dog(k, x, y, d=-1, pose="standing", s=1, bark=False, speak=False):
    sc = PPM * .62 * s
    st = {"pose": pose, "wag": math.sin(k.t * 9) * (.8 if not bark else .3), "phase": (k.t * 1.4) % 1,
          "blink": E.blink_track(k.t, 3)}
    if bark and int(k.t * 3) % 2 == 0:
        c = k.c
        c.save(); c.translate(x, y); c.scale(1, 1)
        c.restore()
    DOG.draw(k.c, x, y, sc, d, st)
    hx = x + d * (.54 if pose != "sitting" else .414) * sc
    hy = y - (.642 if pose != "sitting" else .671) * sc
    if bark and (k.t * 2.5) % 1 < .55:
        S_wave(k.c, hx + d * 18, hy + 4, d, 26)
    k.rigs["BISCUIT"] = {"head": (hx - d * 20, hy - 10, 40)}
    return hx, hy


def S_wave(c, x, y, d, r=30):
    for j in range(3):
        c.new_path()
        a0 = -0.6 if d > 0 else math.pi - .6
        c.arc(x, y, r + j * 16, a0, a0 + 1.2)
        c.set_source_rgba(1, 1, 1, .85 - j * .22); c.set_line_width(5); c.stroke()


def crowd_walkers(k, y, n=10, seed=1, scale=.62, speed=1.0, rows=1, avoid=()):
    """Evenly spaced background walkers in two lanes (no stacked twins)."""
    rng = random.Random(seed)
    pal = ("796b68", "af9a89", "6d6467", "a48773", "918685", "776b60", "8a7f99", "6f7f8a")
    for i in range(n):
        d = 1 if i % 2 == 0 else -1
        x0 = (i + rng.uniform(.3, .7)) * 2700 / n
        sp = .9 * speed
        x = (x0 + d * 120 * sp * k.t) % 2700 - 150
        yy, sc = (y, scale) if d == 1 else (y - 30, scale * .92)
        ch = I.Ch("CROWD", rng.choice(pal), hair=rng.choice((None, "cap", "bun", None)))
        pose = A.merge(I.walk(k.t + i * .3, sp * .9, facing=d), emo="neutral", mouth=0)
        I.draw_char(k.c, ch, x, yy, 440 * sc * rng.uniform(.96, 1.04), pose, .2)


def name_card(c, text, sub, p):
    a = I.clamp(p * 5) * I.clamp((1 - p) * 4)
    if a <= 0:
        return
    c.save()
    c.translate(80 - 40 * (1 - a), 860)
    box(c, 0, 0, 420, 112, "fdf6ea", 16)
    box(c, 0, 0, 14, 112, "f2c94c", 6)
    label(c, text, 210, 44, 48, "2a2533")
    label(c, sub, 210, 88, 26, "6b6177")
    c.restore()


def lang_tag(c, tag, bx, by):
    c.save()
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(24)
    w = c.text_extents(tag).x_advance
    box(c, bx - w / 2 - 14, by - 118, w + 28, 38, "2a2533", 12)
    c.set_source_rgb(1, .86, .4)
    c.move_to(bx - w / 2, by - 91)
    c.show_text(tag)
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


def phone_screen(c, x, y, s, inside=None):
    """A phone held up in world coords: s = px scale; inside(c, x0, y0, w, h) paints the screen."""
    w, h = 90 * s, 170 * s
    box(c, x - w / 2 - 6 * s, y - h / 2 - 8 * s, w + 12 * s, h + 16 * s, "1c1c22", 14 * s)
    box(c, x - w / 2, y - h / 2, w, h, "dfe9f7", 8 * s)
    if inside:
        c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip()
        inside(c, x - w / 2, y - h / 2, w, h)
        c.restore()


def mitten(k, who, hand, rig, scale=1):
    x, y = rig["hands"][hand]
    I._mitten(k.c, CAST[who], x, y, HEIGHT[who] * scale, 0, grip=True)


# ------------------------------------------------------------------ locations
def airport(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    if a in ("year_later", "girl_cries", "leo_answers", "girl_smiles", "ending", "end_wide", "ben_listens"):
        return airport_mirror(k)
    crowd_walkers(k, 1025, 12, seed=2, scale=.42)
    S.suitcase(c, 1790, F, "2f6db0")
    run = a in ("she_runs",)
    if a not in ("pretzel",):
        if run:
            tx = 1530 + 700 * ease(p)
            act(k, "TANAKA", tx, F, A.merge(I.run(t, .9, facing=1), emo="happy"))
        elif a in ("scream_wide", "scream_close", "boy_gone", "walk_past"):
            look = math.sin(t * 2.2) * .9
            act(k, "TANAKA", 1530, F, A.merge(A.shout(t, -1 if look < 0 else 1), emo="scared",
                                               mouth=.55 + .3 * abs(math.sin(t * 7)), look=(look, -.2)))
        else:
            act(k, "TANAKA", 1530, F, A.merge(A.hands_on_head(t, -1, "shock"), look=(-.9, -.1)))
    # Kenji at gate 12 with a pretzel
    if a in ("pretzel", "she_runs"):
        kr = act(k, "KENJI", 2060, F, A.merge(idle(k, -1, "happy"), reach={"l": (-.22, -.62)}))
        x, y = kr["hands"]["r"] if "r" in kr["hands"] else kr["hands"]["l"]
        pretzel(c, *kr["hands"]["l"])
        if a == "pretzel":
            hug_k = ease((p - .45) / .4)
            if hug_k > 0:
                act(k, "TANAKA", 2400 - 200 * hug_k, F, A.merge(I.run(t, .8, facing=-1) if hug_k < 1 else idle(k, -1, "laughcry"),
                                                               emo="laughcry"))
    leo_x = 820
    if a in ("scream_wide", "walk_past", "nod", "she_runs", "slushie", "leo_asks", "since_always", "freeze", "answer",
             "except_you", "ben_think"):
        if a == "slushie":
            drop = ease(p / .5)
            lr = act(k, "LEO", leo_x, F, A.merge(A.recoil(1), emo="shock", look=(.8, -.2)))
            slushie(c, lr, drop, k)
        elif a == "leo_asks":
            act(k, "LEO", leo_x, F, A.merge(A.shout(t, 1, at=True), emo="shock"))
            splash(c, leo_x + 120)
        elif a == "since_always":
            act(k, "LEO", leo_x, F, A.merge(A.hands_on_head(t, 1, "shock")))
            splash(c, leo_x + 120)
        else:
            lr = act(k, "LEO", leo_x, F, A.merge(idle(k, 1, "neutral"), reach={"l": (.24, -.52)}))
            cupx, cupy = lr["hands"]["l"]
            slush_cup(c, cupx, cupy - 30)
            mitten(k, "LEO", "l", lr)
    ben_x = 1130
    if a in ("answer",):
        act(k, "BEN", ben_x, F, A.merge(A.talk(t, 1, .6), emo="smile", reach={"r": (.42, -.80)}))
    elif a in ("since_always",):
        act(k, "BEN", ben_x, F, A.merge(A.shrug(-1), emo="smile", look=(-.8, -.1)))
    elif a == "except_you":
        act(k, "BEN", ben_x, F, A.merge(idle(k, 1, "neutral"), look=(.8, -.05), face_yaw=.3))
    elif a == "ben_think":
        act(k, "BEN", ben_x, F, A.merge(idle(k, 1, "sad"), look=(.2, .3)))
    elif a not in ("pretzel", "scream_close", "boy_gone"):
        act(k, "BEN", ben_x, F, A.merge(idle(k, 1, "smile" if a in ("nod", "she_runs") else "neutral"), look=(.8, -.05)))
    if a == "nod":
        pass


def airport_mirror(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    crowd_walkers(k, 1025, 12, seed=5, scale=.42)
    S.suitcase(c, 1820, F, "7a4ea0")
    if a in ("year_later", "girl_cries"):
        act(k, "GIRL", 1600, F, A.merge(A.wipe_tears(t, -1), look=(-.5, .3)))
        act(k, "LEO", 1000, F, idle(k, 1, "neutral", look=(.9, 0)))
        act(k, "BEN", 760, F, idle(k, 1, "neutral", look=(.9, 0)))
    else:
        smile = a != "leo_answers" or p > .5
        act(k, "GIRL", 1600, F, A.merge(idle(k, -1, "smile" if smile else "sad"), look=(-.8, .2)))
        act(k, "LEO", 1360, F, A.merge(A.crouch(1, "smile"), mouth=.25 + .25 * abs(math.sin(t * 6)) if a == "leo_answers" else 0,
                                        look=(.8, .1)))
        act(k, "BEN", 980 if a != "end_wide" else 1000, F, A.merge(idle(k, 1, "happy"), look=(.8, .2)))
        if a == "end_wide":
            act(k, "AMELIE", 700, F, idle(k, 1, "smile", look=(.8, 0)))
            act(k, "MIA", 520, F, idle(k, 1, "happy", look=(.8, 0)))


def pretzel(c, x, y):
    c.save(); c.translate(x, y - 20)
    c.set_line_width(10); c.set_source_rgb(*I.C("b8743a"))
    c.arc(-10, 0, 16, 0, 7); c.stroke(); c.arc(10, 0, 16, 0, 7); c.stroke()
    c.restore()


def slush_cup(c, x, y, ang=0):
    c.save(); c.translate(x, y); c.rotate(ang)
    poly(c, ((-22, -40), (22, -40), (16, 30), (-16, 30)), "e9eef3")
    poly(c, ((-20, -36), (20, -36), (17, -6), (-17, -6)), "4fa3e8")
    line(c, ((6, -40), (14, -76)), "e05555", 4)
    c.restore()


def slushie(c, rig, drop, k):
    hx, hy = rig["hands"]["l"]
    if drop < 1:
        slush_cup(c, hx + 30 + 60 * drop, hy - 30 + (F - hy) * drop * drop, 2.2 * drop)
    if drop > .9:
        splash(c, hx + 90)


def splash(c, x):
    for dx, r in ((-40, 40), (10, 26), (55, 18), (-80, 14), (90, 10)):
        oval(c, x + dx, F + 4, r * 1.8, r * .35, "4fa3e8")


# ---- kitchen (baby flashback, present family scenes, video call)
def kitchen(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    if a in ("born", "baby_talk", "dumplings"):
        seat = high_chair(c, 1000)
        act(k, "BABY", seat[0], seat[1], K.seated_pose(seat, seat[1], HEIGHT["BABY"],
            A.merge(A.talk(t, 1, .7), emo="smile", look=(.8, -.4))), shadow=False)
        box(c, 905, F - 268, 200, 62, "f2d4a6", 12); box(c, 905, F - 268, 200, 14, "e2c08f", 6)   # high-chair tray hides the lap
        drop = ease((p - .3) / .5) if a == "dumplings" else 0
        if a == "dumplings":
            act(k, "MOM", 1330, F, A.merge(A.hands_on_head(t, -1, "shock") if drop > .05 else idle(k, -1, "neutral"), look=(-.8, .2)))
            for j, (dx, dy) in enumerate(((-150, 210), (-110, 150), (-190, 120), (-140, 60))):
                yy = F - 330 + (330 - dy) * drop + (dy if drop >= 1 else 0) * 0
                oval(c, 1330 + dx, min(F - 8, F - 300 + 290 * drop + j * 10), 24, 17, "f4ead6")
        else:
            act(k, "MOM", 1330, F, A.merge(idle(k, -1, "smile"), reach={"l": (-.20, -.55), "r": (-.30, -.55)}))
            mr = k.rigs["MOM"]
            x, y = mr["hands"]["l"]
            oval(c, x - 30, y - 6, 70, 12, "e8e8f0")
            for j in range(4):
                oval(c, x - 60 + j * 20, y - 18, 13, 9, "f4ead6")
        dl = act(k, "DELIVERY", 1720, F, A.merge(A.recoil(-1) if a != "born" else idle(k, -1, "neutral"),
                                                emo="shock" if a != "born" else "smile", look=(-.9, .2)))
        hx, hy = dl["hands"]["r"]
        box(c, hx - 40, hy - 10, 80, 90, "f5f0e8", 6)
        if a == "baby_talk":
            tag(c, "说错了! 是“饺子”", 1000, F - 520) if False else S_wave(c, 1030, F - 380, 1, 22)
        return
    if a in ("phase", "twelve_years"):
        S.LS.kitchen_table(c)
        act(k, "MOM", 1000, F, A.merge(A.shrug(1), emo="smile", look=(.8, -.1)))
        act(k, "DAD", 1450, F, A.merge(A.talk(t, -1, .3), emo="smile", look=(-.8, -.1)))
        if a == "twelve_years":
            act(k, "BEN", 1220, F, A.merge(idle(k, 1, "smile"), look=(.3, -.2)))
        return
    if a == "cat_guilty":
        CAT.draw(c, 1560, F, PPM, -1, {"pose": "sitting"})
        for j in range(5):
            box(c, 1470 + j * 18, F - 10 - (j % 2) * 6, 8, 30, "f2c14e", 2)
        act(k, "MIA", 1300, F, A.merge(A.hands_on_hips(1), emo="angry", look=(.8, .4)))
        return
    if a in ("video_call", "take_phone", "eleni_says", "promise"):
        S.LS.kitchen_table(c)
        hold = a != "video_call"
        lr = act(k, "LEO", 1450, F, A.merge(A.shrug(-1) if not hold else idle(k, -1, "neutral"), look=(-.8, -.1),
                                             **({} if hold else {"reach": {"l": (-.30, -.70)}})))
        br = act(k, "BEN", 1050, F, A.merge(idle(k, 1, "neutral" if a != "promise" else "smile"),
                                            reach={"r": (.30, -.72)} if hold else {}, look=(.8, -.1)))
        holder, hand = (br, "r") if hold else (lr, "l")
        x, y = holder["hands"][hand]
        phone_screen(c, x, y - 30, .62, eleni_call)
        k.rigs["ELENI"] = {"head": (x, y - 55, 22)}
        return
    if a in ("mia_costume", "next_time"):
        mr = act(k, "MIA", 1380, F, A.merge(idle(k, -1, "happy" if a == "mia_costume" else "sad"),
                                            reach={"l": (-.18, -.55), "r": (.05, -.55)}, look=(-.8, -.3)))
        S.moon_costume(c, mr, HEIGHT["MIA"])
        act(k, "BEN", 1050, F, A.merge(A.talk(t, 1, .3) if a == "next_time" else idle(k, 1, "neutral"),
                                        emo="neutral", look=(.8, .2), reach={"l": (.28, -.66)}))
        bx, by = k.rigs["BEN"]["hands"]["l"]
        phone_screen(c, bx, by - 25, .45)
        return
    if a == "delete_channel":
        br = act(k, "BEN", 1200, F, A.merge(idle(k, 1, "smile"), reach={"l": (.28, -.66)}, look=(.6, .3)))
        bx, by = br["hands"]["l"]
        def scr(c2, x0, y0, w, h):
            box(c2, x0, y0, w, h, "f6f6f6", 0)
            label(c2, "DELETE", x0 + w / 2, y0 + h * .4, 20, "c63c3c")
            label(c2, "CHANNEL?", x0 + w / 2, y0 + h * .55, 16, "333333")
            if p > .5:
                box(c2, x0 + w * .2, y0 + h * .68, w * .6, 26, "c63c3c", 6)
        phone_screen(c, bx, by - 40, .62, scr)
        return
    if a in ("eleni_here", "give_letter"):
        S.LS.kitchen_table(c)
        act(k, "ELENI", 1600, F, A.merge(idle(k, -1, "happy"), look=(-.8, -.1)))
        lr = act(k, "LEO", 1300, F, A.merge(idle(k, -1, "smile"), look=(-.8, -.1),
                                             reach={"r": (-.28, -.60)} if a == "give_letter" else {}))
        br = act(k, "BEN", 1000, F, A.merge(idle(k, 1, "smile"), reach={"r": (.30, -.60)} if a == "give_letter" else {}))
        if a == "give_letter":
            x, y = br["hands"]["r"]
            x2, y2 = lr["hands"]["r"]
            S.letter(c, (x + x2) / 2, (y + y2) / 2, .9)
        return
    # fallback: family kitchen
    act(k, "BEN", 1200, F, idle(k, 1, "smile"))


def eleni_call(c, x0, y0, w, h):
    gradient(c, x0, y0, w, h, "f4e2c8", "e2c7a2")
    ch = CAST["ELENI"]
    I.draw_char(c, ch, x0 + w / 2, y0 + h * 2.35, h * 2.6,
                {"emo": "smile", "mouth": .3, "motion_yaw": 0, "head_overlay": lambda cc: None}, .2)


def high_chair(c, x, y=F):
    for dx in (-75, 75):
        line(c, ((x + dx, y), (x + dx * .5, y - 190)), "e2c08f", 14)
    line(c, ((x - 60, y - 70), (x + 60, y - 70)), "e2c08f", 8)
    box(c, x - 80, y - 210, 160, 24, "f2d4a6", 6)
    box(c, x - 86, y - 400, 26, 210, "e2c08f", 8)
    return (x + 5, y - 210)


def tag(*a):
    pass


# ---- living room (Biscuit, Mia's play, resolution)
SOFA_X = 1950


def living(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    if a == "flash_dog" or a in ("bark_wide", "listen", "biscuit_says", "same_words", "biscuit_again"):
        SOFA.draw(c, 880, F, PPM, 1, {})
        bark = a != "listen" or p > .3
        dog(k, 1260, F, -1, "standing", 1.15, bark=bark)
        if a != "flash_dog":
            br = act(k, "BEN", 1720, F, A.merge(idle(k, -1, "laugh" if a in ("same_words", "biscuit_again") else "neutral"),
                                                look=(-.8, .3), reach={"r": (-.24, -.52), "l": (-.10, -.50)}))
            x, y = br["hands"]["r"]
            oval(c, x - 18, y - 4, 40, 14, "f1f1f1"); box(c, x - 50, y - 8, 64, 26, "f1f1f1", 10)
            if a == "biscuit_again":
                act(k, "MIA", 1500, F, A.merge(idle(k, -1, "laugh"), look=(-.8, .3)))
        return
    if a in ("mia_practice", "mia_says", "forty_times", "home_show", "moon_again", "moon_swahili"):
        SOFA.draw(c, SOFA_X, F, PPM, -1, {})
        show = a in ("home_show", "moon_again", "moon_swahili")
        bounce = abs(math.sin(t * 3))
        mr = act(k, "MIA", 820, F, A.merge(A.cheer(t, 1) if (a in ("mia_says", "moon_again", "moon_swahili") or bounce > .7) else idle(k, 1, "happy"),
                                            emo="happy", look=(.8, -.1)))
        S.moon_costume(c, mr, HEIGHT["MIA"])
        if show:
            IT.sit_on(CHAIR, c, 1240, F, PPM, "BEN", -1, height=hm("BEN"),
                      pose=A.merge(A.clap(t, -1), emo="laugh", look=(-.8, -.3)))
            k.rigs["BEN"] = {"head": (1240, F - 300, 50)}
            act(k, "MOM", 1700, F, A.merge(A.clap(t + .3, -1), emo="happy"))
            act(k, "DAD", 2120, F, A.merge(A.clap(t + .6, -1), emo="happy"))
            dog(k, 1500, F, -1, "sitting", 1)
        else:
            act(k, "BEN", 1450, F, A.merge(A.hands_on_head(t, -1, "neutral") if a == "forty_times" else idle(k, -1, "smile"),
                                            look=(-.8, -.1)))
        return
    if a == "leo_busy":
        SOFA.draw(c, SOFA_X, F, PPM, -1, {})
        lr = act(k, "LEO", 1300, F, A.merge(idle(k, -1, "neutral"), look=(-.2, .6), reach={"l": (-.26, -.55), "r": (-.16, -.55)}))
        x, y = lr["hands"]["l"]
        box(c, x - 60, y - 70, 70, 95, "3b6fc4", 4); label(c, "GREEK", x - 25, y - 32, 15, "ffffff"); label(c, "1", x - 25, y - 6, 26, "ffd74a")
        return
    # default
    act(k, "BEN", 1200, F, idle(k, 1))


def living_dusk(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    SOFA.draw(c, 1700, F, PPM, -1, {})
    if a == "now":
        act(k, "MOM", 1400, F, A.merge(idle(k, -1, "happy"), look=(-.8, -.1)))
        act(k, "DAD", 1650, F, A.merge(idle(k, -1, "happy"), look=(-.8, -.1)))
        act(k, "BEN", 1000, F, A.merge(talk(k, 1, "happy", .4), look=(.8, -.1)))
        act(k, "MIA", 1180, F, A.merge(idle(k, 1, "happy"), look=(.8, -.2)))
        return
    reading = a in ("reads_aloud", "home_line")
    act(k, "ELENI", 1500, F, A.merge(A.wipe_tears(t, -1) if reading else idle(k, -1, "smile"),
                                      emo="laughcry" if reading else "smile", look=(-.8, .2)))
    lr = act(k, "LEO", 1130, F, A.merge(idle(k, 1, "smile"), look=(.3, .6),
                                         reach={"l": (.30, -.62), "r": (.20, -.62)}))
    x, y = lr["hands"]["l"]
    S.letter(c, x - 10, y - 40, 1.7, open_=True)
    act(k, "BEN", 760, F, A.merge(A.talk(t, 1, .3) if a == "lessons" else idle(k, 1, "smile"), emo="smile", look=(.8, .1)))


# ---- classroom (French test)
def classroom_fr(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    write = a == "test_write"
    pose = A.merge(idle(k, 1, "smile"), look=(.6, .4 if write else -.2), head_x=.01 * math.sin(t * 9) if write else 0)
    IT.sit_on(CDESK, c, 900, F, PPM, "BEN", 1, height=hm("BEN"), pose=pose)
    k.rigs["BEN"] = {"head": (960, F - 330, 50)}
    poly(c, ((990, F - 190), (1110, F - 196), (1124, F - 172), (1000, F - 166)), "fbfbf6")
    if a != "test_write":
        label(c, "20/20", 1060, F - 182, 20, "2f8a4b")
    TDESK.draw(c, 1600, F, PPM, -1, {})
    shocked = a in ("dubois_check", "dubois_asks", "test_done")
    act(k, "DUBOIS", 1600, F, A.merge(A.hands_on_head(t, -1, "shock") if a == "dubois_check" else
                                      (A.offer(-1) if a == "dubois_asks" else idle(k, -1, "neutral")),
                                      emo="shock" if shocked else "neutral", look=(-.8, .1)))
    for j in range(2):
        poly(c, ((1420 + j * 120, F - 196), (1520 + j * 120, F - 198), (1526 + j * 120, F - 186), (1416 + j * 120, F - 184)), "fbfbf6")
    if a == "dubois_asks":
        x, y = k.rigs["DUBOIS"]["hands"]["r"] if "r" in k.rigs["DUBOIS"]["hands"] else k.rigs["DUBOIS"]["hands"]["l"]
        box(c, x - 60, y - 70, 90, 120, "fbfbf6", 3)
        for j in range(5):
            line(c, ((x - 50, y - 55 + j * 20), (x + 20, y - 55 + j * 20)), "3b5a9a", 2)


# ---- classroom blow-up
def classroom(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    turn = a in ("kids_turn", "leo_door", "leo_says", "storm_out", "lie", "letter_floor", "flash_leo")
    kids = ("FRIEND",) * (4 if a == "kids_turn" else 3)
    xs = (600, 820, 1040, 1260) if a == "kids_turn" else (420, 700, 980)
    for i, (x, who) in enumerate(zip(xs, kids)):
        look = (1 if turn else .9, -.1)
        IT.sit_on(CDESK, c, x, F, PPM, who, 1, height=hm(who),
                  pose=A.merge(idle(k, 1, "shock" if turn else "smile"), look=look, face_yaw=.9 if turn else .4))
    phone_up = a in ("live_school", "moving_line", "kids_turn")
    br = act(k, "BEN", 1580 if a == "kids_turn" else 1440, F, A.merge(talk(k, 1, "smile", .5) if a == "moving_line" else
                                         idle(k, 1, "scared" if a in ("leo_door", "lie", "storm_out") else "smile"),
                                         look=(.8, -.1), reach={"l": (.30, -.68)} if phone_up else {}))
    if phone_up:
        x, y = br["hands"]["l"]
        def scr(c2, x0, y0, w, h):
            box(c2, x0, y0, w, h, "2a2533", 0); box(c2, x0 + 6, y0 + 6, 40, 16, "e53b3b", 4)
            label(c2, "LIVE", x0 + 26, y0 + 15, 11, "ffffff")
            for j in range(4):
                oval(c2, x0 + 20 + (j * 23 + t * 40) % (w - 20), y0 + h - ((t * 60 + j * 37) % h), 7, 7, "ffd74a")
        phone_screen(c, x, y - 28, .5, scr)
    if a == "kids_turn":
        act(k, "LEO", 2050, F, A.merge(idle(k, -1, "sad"), look=(-.9, -.05)))
    if a in ("leo_door", "leo_says", "storm_out", "flash_leo"):
        out = ease(p) if a == "storm_out" else 0
        d = 1 if a == "storm_out" else -1
        lx = 2050 + 300 * out
        pose = (A.merge(I.walk(t, .9, facing=1), emo="angry") if a == "storm_out" else
                A.merge(A.shout(t, -1, at=True), emo="angry", look=(-.9, -.05)))
        act(k, "LEO", lx, F, pose)
        if a == "storm_out":
            fall = ease((p - .2) / .5)
            S.letter(c, 2080 + 40 * fall, F - 260 + 240 * fall, 1.0, ang=.7 + 1.6 * fall)
    if a == "letter_floor":
        S.letter(c, 2060, F - 20, 1.2, ang=.15)
    if a == "flash_leo":
        pass


# ---- cafeteria
def cafeteria(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    if a in ("lunch_alone", "alone_close"):
        for who, x, d in (("LEO", 1260, 1), ("FRIEND", 1560, -1)):
            pose = A.merge(talk(k, d, "laugh", .3) if who == "FRIEND" else idle(k, d, "laugh"), look=(.8 * d, .1))
            act(k, who, x, F - 40, K.seated_pose((x, F - 40 - .44 * PPM), F - 40, HEIGHT[who], pose), shadow=False)
        CAF.draw(c, 1400, F + 20, PPM, 1, {})
        box(c, 1330, F - 200, 120, 80, "3b6fc4", 4); label(c, "GREEK CLUB", 1390, F - 160, 16, "ffffff")
        IT.sit_on(CHAIR, c, 380, F, PPM, "BEN", 1, height=hm("BEN"), pose=A.merge(idle(k, 1, "sad"), look=(.8, .1)))
        CAF.draw(c, 600, F + 20, PPM, 1, {})
        ty = F + 20 - .76 * PPM
        box(c, 440, ty - 10, 130, 12, "c9b79a", 3); oval(c, 475, ty - 16, 22, 8, "e8c26a"); oval(c, 530, ty - 16, 18, 8, "8cc06a")
        k.rigs["BEN"] = {"head": (430, F - 330, 50)}
        return
    whisper = a in ("whisper", "amelie_says", "amelie_whisper2")
    if a != "amelie_arrives" or p > .55:
        for who, x, d, pose in (("AMELIE", 1260, 1, A.merge(A.nervous(t, 1) if whisper else idle(k, 1, "neutral"),
                                                         emo="blush" if whisper else ("neutral" if a == "less_cute" else "smile"),
                                                         look=(.8, .2), reach={"r": (.25, -.86)} if whisper else {})),
                                ("FRIEND", 1560, -1, A.merge(idle(k, -1, "laugh" if whisper else "smile"), look=(-.8, .1)))):
            seat = (x, F - 40 - .44 * PPM)
            act(k, who, x, F - 40, K.seated_pose(seat, F - 40, HEIGHT[who], pose), shadow=False)
    else:
        ax = 2300 - 1040 * ease(p / .55)
        act(k, "AMELIE", ax, F, A.merge(I.walk(t, .8, facing=-1), emo="smile"))
        act(k, "FRIEND", 1560, F - 40, K.seated_pose((1560, F - 40 - .44 * PPM), F - 40, HEIGHT["FRIEND"],
                                                     idle(k, -1, "smile")), shadow=False)
    CAF.draw(c, 1400, F + 20, PPM, 1, {})
    CUP.draw(c, 1420, F + 20 - .76 * PPM, PPM, 1, {})
    if a in ("milk_nose",):
        br = act(k, "BEN", 640, F, A.merge(A.recoil(1), emo="shock", look=(.8, 0)))
        hx, hy, r = br["head"]
        for j in range(5):
            oval(c, hx + r * .9 + j * 18 + 40 * p, hy + 10 + j * 6 + 20 * p, 10 - j, 6, "ffffff")
    elif a == "ben_smiles":
        act(k, "BEN", 760, F, A.merge(I.walk(t, .7, facing=1), emo="happy", look=(.8, 0)))
    else:
        br = act(k, "BEN", 640, F, A.merge(idle(k, 1, "neutral" if not whisper else "shock"), look=(.8, -.05),
                                            reach={"l": (.26, -.55)}))
        x, y = br["hands"]["l"]
        box(c, x - 18, y - 60, 40, 64, "e8f1fb", 4); poly(c, ((x - 18, y - 60), (x + 2, y - 80), (x + 22, y - 60)), "d5e4f4")
        mitten(k, "BEN", "l", br)


# ---- schoolyard
def schoolyard(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    if a == "ben_intro":
        act(k, "BEN", 1150, F, A.merge(talk(k, 1, "smile", .3), mouth=0, look=(.3, -.1), face_yaw=.25))
        return
    if a == "cool_walk":
        x = 500 + 900 * p
        act(k, "BEN", x, F, A.merge(I.walk(t, .8, facing=1), emo="happy", look=(.8, -.1)))
        act(k, "LEO", x - 260, F, A.merge(I.walk(t + .2, .8, facing=1), emo="smile"))
        return
    if a == "leo_busy":
        lr = act(k, "LEO", 1380, F, A.merge(idle(k, -1, "neutral"), look=(-.2, .6), reach={"l": (-.26, -.55), "r": (-.16, -.55)}))
        x, y = lr["hands"]["l"]
        box(c, x - 60, y - 70, 70, 95, "3b6fc4", 4); label(c, "GREEK", x - 25, y - 32, 15, "ffffff"); label(c, "1", x - 25, y - 6, 26, "ffd74a")
        return
    if a == "weekends":
        act(k, "BEN", 1000, F, A.merge(A.talk(t, 1, .4), emo="happy"))
        act(k, "FARMER", 1350, F, A.merge(idle(k, -1, "happy"), look=(-.8, 0)))
        return
    refuse = a in ("read_myself", "zip")
    br = act(k, "BEN", 980, F, A.merge(A.offer(1) if a == "want_read" else idle(k, 1, "smile"),
                                        emo="smile" if a != "zip" else "neutral", look=(.8, -.1)))
    lr = act(k, "LEO", 1380, F, A.merge(A.refuse(t, -1) if refuse else (A.shrug(-1) if a == "someday" else idle(k, -1, "smile")),
                                         emo="neutral" if refuse else "smile", mouth=k.rigs.get("_", 0) and 0,
                                         look=(-.8, -.05), reach={"r": (.30, -.60)} if a in ("leo_letter", "letter_insert", "want_read") else {}))
    if a in ("leo_letter", "letter_insert", "want_read"):
        x, y = lr["hands"]["r"]
        S.letter(c, x + 40, y - 20, 1.1 if a != "letter_insert" else 1.6, ang=-.2)
    if a == "flash_leo":
        pass


# ---- zoo
def zoo(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    loud = a in ("dogs_call", "dogs_say", "wave_louder")
    for i, (x, base) in enumerate(((1250, 1.25), (1430, 1.2), (1700, 1.15))):
        call = (abs(math.sin(t * (8 if loud else 2) + i))) if (loud and i == 0) else 0
        jump = 18 * abs(math.sin(t * 6)) if (a == "wave_louder" and i == 0) else 0
        S.prairie_dog(c, x, 960 - jump, base * (1.25 if a == "wave_louder" and i == 0 else 1), -1, call)
    k.rigs["PRAIRIE"] = {"head": (1240, 960 - 150, 30)}
    S.zoo_fence(c)
    wave = a in ("wave_louder",)
    act(k, "BEN", 760, 1250, A.merge(I.wave(t) if wave else (A.cheer(t, 1) if a == "zoo_wide" else idle(k, 1, "happy")),
                                       emo="happy", look=(.8, .2)))
    act(k, "MIA", 470, 1250, A.merge(A.clap(t, 1), emo="laugh", look=(.8, .2)))


# ---- hospital
def hospital(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    S.iv_stand(c, 500, F)
    IT.lie_in_bed(BED, c, 820, F, PPM, "FARMER", 1, height=hm("FARMER"))
    nurse_pose = A.merge(A.recoil(-1) if a == "allergic" else idle(k, -1, "neutral"), emo="shock" if a == "allergic" else "neutral",
                         look=(-.8, .1), reach={"r": (-.35, -.62 + (.25 * ease(p) if a == "needle_down" else 0))})
    nr = act(k, "NURSE", 1260, F, nurse_pose)
    x, y = nr["hands"]["r"]
    box(c, x - 70, y - 8, 64, 14, "e8f4f8", 4); line(c, ((x - 70, y - 1), (x - 100, y - 1)), "9aa6a8", 3)
    act(k, "SCIENTIST", 1560, F, A.merge(A.shrug(-1) if a == "er_wide" else idle(k, -1, "neutral"), emo="neutral", look=(-.8, -.1)))
    bpose = A.merge(talk(k, -1, "neutral", .6) if a == "allergic" else idle(k, -1, "neutral"), look=(-.8, -.05),
                    reach={"l": (-.40, -.78)} if a == "allergic" else {"r": (-.18, -.50)})
    br = act(k, "BEN", 1880, F, bpose)
    bx, by = br["hands"]["r"]
    box(c, bx - 6, by - 26, 18, 34, "f4f4f4", 6)


# ---- studio / news
def studio(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    G = 1110
    if a == "team":
        for i, x in enumerate((900, 1150, 1650)):
            act(k, "MINISTER", x, G, A.merge(A.talk(t + i, 1 if x < 1300 else -1, .3), emo="neutral"))
        act(k, "BEN", 1400, G, A.merge(idle(k, -1, "sad"), look=(-.8, .2)))
        return
    act(k, "REPORTER", 1000, G, A.merge(A.talk(t, 1, .5), emo="smile", look=(.8, -.1)))
    act(k, "BEN", 1350, G, A.merge(idle(k, -1, "happy"), look=(-.8, -.1)))
    lr = act(k, "LEO", 1750, G, A.merge(idle(k, -1, "happy"), reach={"r": (-.30, -.72)}, look=(-.8, -.05)))
    x, y = lr["hands"]["r"]
    phone_screen(c, x, y - 25, .45)


def studio_overlay(c, a, p):
    if a in ("news", "leo_films"):
        box(c, 0, 900, 1920, 110, "c63c3c", 0)
        label(c, "THE TRANSLATOR KID", 760, 955, 54, "ffffff")
        box(c, 1500, 915, 380, 80, "ffffff", 6)
        label(c, "12 YEARS OLD", 1690, 955, 34, "c63c3c")


# ---- lab (last speaker)
def lab(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    cry = a == "everyone_cries" or (a == "answer_old" and p > .7)
    if a == "writes":
        sr = act(k, "SCIENTIST", 1750, F, A.merge(idle(k, -1, "happy"), look=(-.3, .6), reach={"l": (-.28, -.55), "r": (-.18, -.50)}))
        x, y = sr["hands"]["l"]
        box(c, x - 70, y - 50, 90, 110, "fbf6e8", 4)
        for j in range(5):
            line(c, ((x - 60, y - 35 + j * 18), (x - 60 + 70 * min(1, max(0, p * 5 - j)), y - 35 + j * 18)), "3b5a9a", 3)
    if a != "writes":
      act(k, "SCIENTIST", 1750, F, A.merge(A.wipe_tears(t, -1) if a == "everyone_cries" else idle(k, -1, "neutral"),
                                          emo="laughcry" if a == "everyone_cries" else "shock" if a == "answer_old" else "neutral",
                                          look=(-.8, -.1)))
    act(k, "OLDMAN", 1380, F, A.merge(A.wipe_tears(t, -1) if cry else idle(k, -1, "neutral"),
                                      emo="laughcry" if cry else "neutral", look=(-.8, -.1)))
    act(k, "BEN", 1000, F, A.merge(A.talk(t, 1, .4) if a == "answer_old" else idle(k, 1, "smile"), emo="smile", look=(.8, -.1)))


# ---- mall / restaurant
def mall(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    crowd_walkers(k, 1030, 6, seed=7, scale=.5, speed=.8, avoid=(700, 1420, 1960))
    S.round_table(c, 1650, F, 1)
    left = a in ("walks_out", "marco_alone", "laugh_stop")
    giu_out = ease(p / .7) if a == "walks_out" else (1 if a in ("marco_alone", "laugh_stop") else 0)
    shock = a in ("chat_explodes", "giulia_reads", "giulia_says", "walks_out", "marco_alone")
    IT.sit_on(CHAIR, c, 1420, F, PPM, "MARCO", 1, height=hm("MARCO"),
              pose=A.merge(A.hands_on_head(t, 1, "shock") if shock else idle(k, 1, "smile" if a != "marco_alone" else "sad"),
                           look=(.7, -.2)))
    S.tiramisu(c, 1620, F - 186, 1.2)
    if a == "marco_whisper":
        act(k, "WAITER", 1180, F, A.merge(idle(k, 1, "smile"), look=(.8, .2), lean=.1))
    if giu_out < 1 and a != "marco_whisper":
        gx = 1960 + 500 * giu_out
        reading = a in ("giulia_reads", "giulia_says", "chat_explodes")
        gr = act(k, "GIULIA", gx, F, A.merge(I.walk(t, .9, facing=1) if a == "walks_out" else
                                               (A.refuse(t, -1) if a == "giulia_says" else idle(k, -1, "smile" if not reading else "angry")),
                                               emo="angry" if (reading or a == "walks_out") else "smile",
                                               look=(-.8, -.05), reach={"l": (.30, -.62)} if reading else {}))
        if reading:
            x, y = gr["hands"]["l"]
            PHONE.draw(c, x, y + 20, PPM * 1.3, 1, {"screen": "on"})
    elif a == "marco_whisper":
        IT.sit_on(CHAIR, c, 1880, F, PPM, "GIULIA", -1, height=hm("GIULIA"), pose=A.merge(idle(k, -1, "happy"), look=(-.8, -.1)))
    laugh = a in ("chat_explodes", "laugh_stop") and (a != "laugh_stop" or p < .5)
    br = act(k, "BEN", 700, F, A.merge(A.talk(t, 1, .7) if a in ("ring_line", "live", "mall_wide") else idle(k, 1, "laugh" if laugh else ("sad" if a == "laugh_stop" else "smile")),
                                        emo="laugh" if laugh else ("sad" if a == "laugh_stop" else "smile"),
                                        look=(.6, -.2), reach={"l": (.42, -.95)},
                                        lean=.12 if a == "lean_mic" else 0))
    x, y = br["hands"]["l"]
    line(c, ((x, y), (x + 60, y - 120)), "3a3a3a", 6)
    box(c, x + 30, y - 220, 80, 120, "1c1c22", 10)
    box(c, x + 22, y - 260, 60, 30, "e53b3b", 6); label(c, "LIVE", x + 52, y - 245, 20, "ffffff")
    mitten(k, "BEN", "l", br)
    if a in ("chat_explodes", "ring_line", "giulia_reads"):
        rng = random.Random(3)
        for j in range(14):
            sx = 500 + rng.uniform(0, 1600); sp = rng.uniform(140, 260)
            sy = F - ((t * sp + rng.uniform(0, 900)) % 900)
            if any(abs(sx - fx) < 120 and abs(sy - fy) < 120 for fx, fy in ((700, F - 330), (1440, F - 330), (1960, F - 380))):
                continue
            laugh_emoji(c, sx, sy)


# ---- embassy / stage / porch
def embassy(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    act(k, "MINISTER", 760, F, A.merge(A.talk(t, 1, .3), emo="smile", look=(.8, -.1)))
    act(k, "MINISTER", 1560, F, A.merge(A.talk(t + 1, -1, .3), emo="smile", look=(-.8, -.1)))
    br = act(k, "BEN", 1160, F, A.merge(A.talk(t, 1, .4) if a == "embassy_wide" else idle(k, 1, "neutral"),
                                         emo="smile" if a == "embassy_wide" else "neutral",
                                         look=(.2, .3 if a == "busy_reply" else -.1),
                                         reach={"r": (.25, -.62)} if a == "busy_reply" else {}))
    DTABLE.draw(c, 1160, F + 60, PPM, 1, {})
    for x in (980, 1340):
        oval(c, x, F + 60 - .75 * PPM - 4, 44, 9, "f4f0e6")
    if a == "busy_reply":
        x, y = br["hands"]["r"]
        def scr(c2, x0, y0, w, h):
            box(c2, x0, y0, w, h, "f4f4f4", 0)
            box(c2, x0 + 8, y0 + 12, w * .7, h * .35, "f7dc6f", 6)
            box(c2, x0 + w * .45, y0 + h * .62, w * .48, 24, "2f7de1", 8)
            label(c2, "busy", x0 + w * .69, y0 + h * .62 + 13, 14, "ffffff")
        phone_screen(c, x + 6, y - 35, .62, scr)


def stage(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    mr = act(k, "MIA", 1300, 900, A.merge(idle(k, 1, "sad"), look=(.4, .4) if a != "stage_wide" else (.3, .3),
                                          reach={"l": (.18, -.55), "r": (-.05, -.55)}), scale=1.3)
    S.moon_costume(c, mr, HEIGHT["MIA"] * 1.3)
    seats = (1150, 1400, 1650, 1900)
    for x in seats:
        K.seat(c, x, 1220, 1350, w=200, color="9c2b3a")
    for who, x in (("MOM", 1150), ("DAD", 1400)):
        pose = A.merge(idle(k, 1, "sad"), look=(.3, -.6))
        if who == "MOM" and a == "mom_photo":
            pose = A.merge(pose, reach={"l": (.25, -.75)})
        r = act(k, who, x, 1350, K.seated_pose((x, 1220), 1350, HEIGHT[who], pose), shadow=False)
        if who == "MOM" and a == "mom_photo":
            hx, hy = r["hands"]["l"]
            phone_screen(c, hx, hy - 25, .45)
    box(c, 1605, 1090, 90, 60, "f6f2e8", 3); label(c, "BEN", 1650, 1122, 26, "4a4a4a")
    if a == "flash_seat":
        pass


def porch(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    G = 1100
    if a in ("dad_waits_wide", "dad_says"):
        act(k, "DAD", 1000, 1000, A.merge(A.arms_crossed(1, "sad") if a == "dad_waits_wide" else A.talk(t, 1, .3),
                                          emo="sad", look=(.8, .1)))
        bx = 1600 - (300 * ease(p) if a == "dad_waits_wide" else 0)
        act(k, "BEN", bx, G + 60, A.merge(I.walk(t, .7, facing=-1) if a == "dad_waits_wide" and p < .95 else idle(k, -1, "shame"),
                                          emo="sad", look=(-.8, -.2)))
        return
    if a in ("leo_boxes", "leo_boxes_day", "leo_opens", "sorry", "leo_looks", "keys"):
        # Leo's front door (right house)
        open_k = ease(p / .5) if a == "leo_opens" else (1 if a != "leo_boxes" and a != "leo_boxes_day" else 0)
        if a in ("leo_boxes", "leo_boxes_day"):
            return
        lr = act(k, "LEO", 2050, G + 60, A.merge(idle(k, -1, "sad" if a != "keys" else "neutral"), look=(-.8, 0),
                                                 reach={"r": (-.25, -.55)} if a == "keys" else {}))
        if a == "keys":
            x, y = lr["hands"]["r"]
            for j in range(3):
                line(c, ((x, y), (x - 12 + j * 12, y + 34)), "d9b44a", 4)
            oval(c, x, y, 10, 10, "c0c0c0")
        bpose = A.merge(A.plead(t, 1) if a == "sorry" else idle(k, 1, "sad"), emo="sad", look=(.8, -.1))
        act(k, "BEN", 1700, G + 60, bpose)
        return
    # birthday on the steps
    sit_pose = A.merge(idle(k, 1, "sad"), look=(.6, .5), reach={"l": (.30, -.40), "r": (.18, -.40)})
    if a == "phone_buzz":
        sit_pose = A.merge(idle(k, 1, "sad"), look=(.5, .6), reach={"l": (.28, -.55), "r": (.18, -.40)})
    IT.sit_on(BENCH, c, 880, G, PPM, "BEN", 1, height=hm("BEN"), pose=sit_pose)
    bh = hm("BEN") * PPM
    k.rigs["BEN"] = {"head": (880 + .02 * bh, G - .80 * bh, .085 * bh), "hands": {"l": (880 + .21 * bh, G - .30 * bh)}}
    if a == "phone_buzz":
        bx, by = k.rigs["BEN"]["hands"]["l"]
        jig = 3 * math.sin(t * 60) if (t * 2) % 1 < .3 else 0
        def scr(c2, x0, y0, w, h):
            box(c2, x0, y0, w, h, "f4f4f4", 0); box(c2, x0 + 4, y0 + 10, w - 8, h * .3, "7cc4f0", 6)
            label(c2, "AD", x0 + w / 2, y0 + 10 + h * .15, 13, "ffffff")
        phone_screen(c, bx + jig, by - 25, .45, scr)
    lit = a not in ("give_cake", "letter_pocket")
    S.cake(c, 1135, 1098, 1.0, lit=lit)
    if a in ("biscuit_sits", "biscuit_cake", "give_cake", "letter_pocket"):
        come = ease(p / .6) if a == "biscuit_sits" else 1
        dx = 1330 + 500 * (1 - come)
        if come < 1:
            dog(k, dx, 1098, -1, "walking", 1)
        else:
            dog(k, 1330, 1098, -1, "sitting", 1)
    if a == "letter_pocket":
        S.letter(c, 1000, 1020, 1.3, ang=-.1)


# ---- harbor
def harbor(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    wy = S.HARBOR_WATER
    tide = .35 + .4 * (p if a == "tide_out" else 0)
    if a in ("flash_whale", "whale_arrive", "tide_out", "whale_says", "mother_sings"):
        rise = 20 * math.sin(t * 1.3)
        WHALE.draw(c, 1150, wy + 10 + rise, PPM * .26, 1, {"size": "adult", "pose": "sing" if a == "mother_sings" else "surface"})
        WHALE.draw(c, 2080, wy + 5 - rise * .5, PPM * .26, -1, {"size": "calf", "pose": "surface"})
        sea_front(c, wy)
        HARBOR.draw_net(c, 1880, wy + 20, PPM * .2, 4)
        k.rigs["WHALE"] = {"head": (1150 + 560, wy - 60, 60)}
        if a == "flash_whale":
            spout(c, 1425, wy - 40 + rise, t)
        if a in ("whale_arrive", "tide_out", "whale_says"):
            HARBOR.draw_pier(c, 420, PIER, PPM, 7, 1)
            act(k, "BEN", 900, PIER, A.merge(idle(k, 1, "shock" if a != "whale_says" else "neutral"), look=(.9, .2)))
        return
    if a in ("pier_crowd", "everyone_calls", "mic_push", "cameras_off", "cheer", "ear_boat", "nets_plan"):
        WHALE.draw(c, 1500, wy + 40, PPM * .17, 1, {"size": "adult", "pose": "surface"})
        WHALE.draw(c, 2200, wy + 30, PPM * .17, -1, {"size": "calf", "pose": "surface"})
        sea_front(c, wy)
        HARBOR.draw_net(c, 2050, wy + 20, PPM * .17, 4)
        HARBOR.draw_pier(c, 420, PIER, PPM, 7, 1)
        for row in range(4, -1, -1):
            crowd_row(k, 0, 980 - row * 60, PIER - 10 - row * 34, scale=.86 - .08 * row, seed=row, cheer=a == "cheer")
        if a in ("everyone_calls", "mic_push", "cameras_off"):
            rr = act(k, "REPORTER", 760, PIER, A.merge(idle(k, 1, "smile"), look=(.8, -.1),
                                                     reach={"l": (.42 + .1 * ease(p) if a == "mic_push" else .42, -.62)}))
            x, y = rr["hands"]["l"]
            box(c, x, y - 18, 60, 22, "2b2b2b", 6); oval(c, x + 64, y - 7, 16, 16, "555555")
        if a == "ear_boat":
            BOAT.draw(c, 1640, wy + 70, PPM * .5, -1, {"rock": .3 * math.sin(t * 1.4)})
            act(k, "BEN", 1180, PIER, A.merge(A.kneel(1, "neutral"), look=(.6, .6), lean=.16, reach={"l": (.27, -.47), "r": (.14, -.36)}))
            S_wave(c, 1300, PIER - 150, -1, 40)
        elif a == "cheer":
            pass
        elif a == "nets_plan":
            act(k, "BEN", 1080, PIER, A.merge(A.talk(t, 1, .4), emo="neutral", reach={"r": (.42, -.70)}))
        else:
            act(k, "BEN", 1080, PIER, A.merge(A.talk(t, -1, .5) if a == "cameras_off" else idle(k, -1, "scared"),
                                              emo="neutral", look=(-.8, -.1)))
        return
    # boat scenes
    rock = math.sin(t * 1.4) * .4
    bxw = 1300
    boat_y = wy + 60
    if a in ("calf_turns", "mother_sings", "boat_nets", "countdown", "bell_ring", "calf_scared", "sing_calf"):
        WHALE.draw(c, 380, wy - 40, PPM * .12, 1, {"size": "adult", "pose": "surface"})
        sea_front(c, wy)
        HARBOR.draw_net(c, 700, wy + 20, PPM * .12, 4)
    if a in ("proposal", "yes"):
        BOAT.draw(c, bxw, boat_y, PPM * .8, 1, {"rock": rock})
        deck = boat_y - BOAT.meta["contacts"]["deck"] * PPM * .8
        mr = act(k, "MARCO", bxw - 20, deck, A.merge(A.kneel(1, "happy"), look=(.8, -.4), reach={"r": (.30, -.42)}), scale=.8)
        rx, ry = mr["hands"]["r"]
        box(c, rx - 4, ry - 30, 34, 26, "b0263a", 5); oval(c, rx + 13, ry - 34, 9, 9, "ffd76a")
        act(k, "GIULIA", bxw + 280, deck, A.merge(A.clap(t, -1) if a == "yes" else idle(k, -1, "shock"),
                                                 emo="laughcry" if a == "yes" else "shock"), scale=.8)
        return
    BOAT.draw(c, bxw, boat_y, PPM * .8, 1, {"rock": rock})
    deck = boat_y - BOAT.meta["contacts"]["deck"] * PPM * .8
    gx, gy = BOAT.meta["contacts"]["grip"]
    bx, by = BOAT.meta["contacts"]["bell_grip"]
    sc = .8
    lh = HEIGHT["LEO"] * sc
    act(k, "LEO", bxw + (gx - .32) * PPM * sc, deck,
        A.merge(idle(k, 1, "neutral" if a not in ("idiot",) else "laugh"),
                look=(.9, 0) if a not in ("thank_you", "idiot") else (-.9, 0),
                reach={"l": ((.32 * PPM * sc) / lh, -min(1.0, gy - BOAT.meta["contacts"]["deck"]) * PPM * sc / lh)},
                mouth=0), scale=sc)
    bh = HEIGHT["BEN"] * sc
    ring = a in ("bell_ring", "boat_nets", "countdown", "calf_turns")
    sing = a in ("calf_scared", "sing_calf")
    swing = .04 * math.sin(t * 12) if ring else 0
    act(k, "BEN", bxw - 1.1 * PPM * sc, deck,
        A.merge(idle(k, 1, "happy" if a in ("boat_quiet", "thank_you", "idiot", "calf_turns") else ("sad" if sing else "neutral")),
                look=(.6, -.3) if not sing else (.9, .5), lean=.12 if a == "sing_calf" else 0,
                mouth=.35 + .25 * math.sin(t * 4) if a == "sing_calf" else 0,
                reach={} if sing else {"l": (((bx + 1.1) * PPM * sc) / bh + swing, -(by - BOAT.meta["contacts"]["deck"]) * PPM * sc / bh)}),
        scale=sc)
    if ring:
        for j in range(3):
            c.new_path(); c.arc(bxw + bx * PPM * sc, boat_y - by * PPM * sc, 40 + j * 22 + 20 * ((t * 2) % 1), -1.2, 1.2)
            c.set_source_rgba(1, .9, .5, .8 - .25 * j); c.set_line_width(5); c.stroke()
    if a == "sing_calf":
        for j in range(4):
            r = 30 + ((t * 90 + j * 40) % 160)
            c.new_path(); c.arc(bxw - 1.1 * PPM * sc + 120, deck - .75 * bh, r, -.6, .6)
            c.set_source_rgba(.8, .95, 1, max(0, 1 - r / 190)); c.set_line_width(5); c.stroke()
        for j in range(3):
            q = (t * .6 + j / 3) % 1
            nx, ny = bxw - 1.1 * PPM * sc + 140 + 380 * q, deck - .8 * bh - 60 * math.sin(q * 3.1) + 30 * j
            c.set_source_rgba(1, 1, 1, 1 - q)
            c.new_path(); c.arc(nx, ny, 11, 0, 6.3); c.fill()
            c.rectangle(nx + 8, ny - 46, 5, 46); c.fill()
            c.rectangle(nx + 8, ny - 46, 20, 7); c.fill()
    if a in ("calf_turns", "boat_quiet", "thank_you", "idiot", "bell_ring", "countdown", "boat_nets", "calf_scared", "sing_calf"):
        follow = ease(p) if a == "calf_turns" else (1 if a in ("boat_quiet", "thank_you", "idiot") else 0)
        WHALE.draw(c, (1780 if a in ("calf_scared", "sing_calf") else 2050) - 500 * follow, wy + 70 + 10 * math.sin(t * 2), PPM * .3, -1, {"size": "calf", "pose": "swim"})


def laugh_emoji(c, x, y, r=26):
    oval(c, x, y, r, r, "ffd74a")
    for dx in (-.35, .35):
        c.new_path(); c.arc(x + dx * r, y - .2 * r, .16 * r, math.pi, 2 * math.pi)
        c.set_source_rgb(*I.C("8a5a00")); c.set_line_width(3); c.stroke()
    c.new_path(); c.arc(x, y + .1 * r, .5 * r, 0, math.pi); c.close_path()
    c.set_source_rgb(*I.C("8a3a1a")); c.fill()
    oval(c, x - .75 * r, y + .05 * r, .14 * r, .22 * r, "7cc4f0"); oval(c, x + .75 * r, y + .05 * r, .14 * r, .22 * r, "7cc4f0")


def sea_front(c, wy):
    """Water in front of the whales' submerged parts."""
    c.save()
    c.rectangle(0, wy + 6, 2400, 1350 - wy)
    c.set_source_rgba(.29, .62, .80, .38); c.fill()
    for j in range(14):
        x = (j * 197) % 2400
        line(c, ((x, wy + 20 + (j % 4) * 30), (x + 90, wy + 20 + (j % 4) * 30)), "d8f0fb", 3)
    c.restore()


def crowd_row(k, x0, x1, y, scale=.6, seed=0, cheer=False):
    rng = random.Random(seed + 11)
    pal = ("796b68", "af9a89", "6d6467", "a48773", "918685", "776b60")
    n = int((x1 - x0) / (120 * scale / .6))
    for i in range(n):
        x = x0 + (i + .5) * (x1 - x0) / n + rng.uniform(-10, 10)
        ch = I.Ch("CROWD", rng.choice(pal), hair=rng.choice((None, "cap", None)))
        pose = A.merge(A.cheer(k.t + i * .2, 1) if cheer else A.offer(1), emo="happy" if cheer else "neutral",
                       reach={} if cheer else {}, mouth=0, look=(.8, -.1))
        I.draw_char(k.c, ch, x, y, 440 * scale, pose, .2)


def spout(c, x, y, t):
    """Blow: a soft translucent plume rising from the blowhole at (x, y)."""
    wob = 6 * math.sin(t * 4)
    for alpha, grow in ((.35, 1.25), (.75, 1.0)):
        c.new_path(); c.move_to(x - 7, y)
        c.curve_to(x - 14, y - 90, x - 40 * grow + wob, y - 150, x - 75 * grow + wob, y - 175)
        c.curve_to(x - 40 * grow, y - 225 * grow, x + 40 * grow, y - 225 * grow, x + 75 * grow + wob, y - 175)
        c.curve_to(x + 40 * grow + wob, y - 150, x + 14, y - 90, x + 7, y)
        c.close_path(); c.set_source_rgba(.93, .97, 1, alpha); c.fill()
    for j in range(9):
        a = -math.pi / 2 + (j - 4) * .38
        r = 95 + 25 * ((t * 1.5 + j * .37) % 1)
        oval(c, x + r * math.cos(a), y - 150 + .7 * r * math.sin(a) + 40, 6, 6, "e9f6ff")


def street(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    G = 1155
    if a == "bigger":
        act(k, "BEN", 1100, G, A.merge(idle(k, 1, "happy"), look=(.8, -.4)))
    elif a == "warning":
        act(k, "BEN", 1200 + 200 * p, G, A.merge(I.walk(t, .6, facing=1), emo="neutral", look=(.4, .4),
                                                 reach={"l": (.26, -.66)}))
        bx, by = k.rigs["BEN"]["hands"]["l"]
        phone_screen(c, bx, by - 25, .45)
    elif a == "run_pier":
        act(k, "BEN", 700 + 1100 * p, G, A.merge(I.run(t, 1.0, facing=1), emo="scared"))


# ------------------------------------------------------------------ fact graphics (2D motion graphics)
def fact(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    c.translate(0, 170)
    cx = 1200
    if a in ("babies", "babies_lose"):
        big_text(c, "EVERY BABY CAN HEAR", cx, 300, 64)
        big_text(c, "EVERY LANGUAGE'S SOUNDS", cx, 380, 64, "f7dc6f")
        months = int(p * 10) if a == "babies" else 10
        box(c, 500, 600, 1400, 40, "4a4f7a", 20)
        box(c, 500, 600, 1400 * (months / 10), 40, "7cc4f0", 20)
        big_text(c, f"{months} MONTHS", cx, 740, 70, "ffffff")
        if a == "babies_lose":
            fade = ease(p)
            big_text(c, "MOST BABIES LOSE IT…", cx, 880, 56, "e8a0a0")
            big_text(c, "YOU NEVER DID.", cx, 970, 62, "f7dc6f") if p > .6 else None
    elif a == "languages":
        n = int(7000 * ease(p / .5))
        big_text(c, f"{n:,}", cx, 420, 170, "f7dc6f")
        big_text(c, "LANGUAGES ON EARTH", cx, 520, 60)
        if p > .5:
            rng = random.Random(1)
            for j in range(140):
                x, y = 300 + (j % 20) * 90, 640 + (j // 20) * 55
                dying = j % 2 == 0
                oval(c, x, y, 16, 16, "c96b6b" if dying and p > .7 else "7cc4f0")
            big_text(c, "ALMOST HALF ARE DYING", cx, 1080, 58, "e8a0a0") if p > .7 else None
    elif a == "followers":
        n = int(2_000_000 * ease(p / .8))
        big_text(c, f"{n:,}", cx, 460, 160, "ffffff")
        big_text(c, "FOLLOWERS", cx, 560, 60, "7cc4f0")
        big_text(c, "$500 / HOUR", cx, 760, 90, "8fe0a0")
    elif a == "views":
        n = int(9_000_000 * ease(p / .8))
        big_text(c, f"{n:,}", cx, 520, 170, "ffffff")
        big_text(c, "VIEWS", cx, 620, 64, "f7dc6f")
    elif a == "birthday":
        big_text(c, "2,000,000", cx, 460, 150, "ffffff")
        big_text(c, "HAPPY BIRTHDAYS", cx, 560, 60, "f08bb0")
        big_text(c, "GUESTS: 0", cx, 800, 110, "e8a0a0")
    elif a == "whale_song":
        for j in range(6):
            r = ((t * 260 + j * 160) % 960)
            c.new_path(); c.arc(500, 700, r, -.5, .5)
            c.set_source_rgba(.6, .85, 1, max(0, 1 - r / 960)); c.set_line_width(8); c.stroke()
        big_text(c, "A WHALE'S SONG", cx + 200, 360, 70)
        big_text(c, "CARRIES FOR KILOMETRES", cx + 200, 450, 60, "7cc4f0")


# ------------------------------------------------------------------ dispatch
LOC = {"airport": airport, "kitchen": kitchen, "living": living, "living_dusk": living_dusk, "classroom_fr": classroom_fr,
       "classroom": classroom, "cafeteria": cafeteria, "schoolyard": schoolyard, "zoo": zoo, "hospital": hospital,
       "studio": studio, "lab": lab, "mall": mall, "embassy": embassy, "stage": stage, "porch": porch, "harbor": harbor,
       "bedroom_night": None, "street": street, "fact": fact, "porch_day": None}


def bedroom_night(k):
    c, a, t, p = k.c, k.a, k.t, k.p
    if a in ("mia_sleep", "sleep_talk"):
        IT.lie_in_bed(BED, c, 960, F, PPM, "MIA", 1, height=hm("MIA"))
        CAT.draw(c, 1500, F, PPM, -1, {"pose": "sitting"})
        for j in range(4):
            box(c, 1440 + j * 14, F - 12, 7, 28, "f2c14e", 2)
        act(k, "BEN", 1800, F, A.merge(idle(k, -1, "laugh" if a == "sleep_talk" else "neutral"), look=(-.8, .3)))
    else:  # ben_sleep_moon
        IT.lie_in_bed(BED, c, 1100, F, PPM, "BEN", 1, height=hm("BEN"))
        _w = ("I'm the moon!", "Je suis la lune!", "Ich bin der Mond!", "Soy la luna!", "Sono la luna!",
                 "我是月亮!", "Ana al-qamar!", "Ya luna!")
        pass


LOC["bedroom_night"] = bedroom_night
LOC["kitchen"] = kitchen
LOC["porch_day"] = porch


def play(c, shot, u, t, rigs):
    k = Ctx(c, shot, u, t, rigs)
    LOC[shot.stage](k)


MOON = ("I'm the moon!", "Je suis la lune!", "Ich bin der Mond!", "¡Soy la luna!", "Sono la luna!",
        "我是月亮!", "Ana al-qamar!", "Ya luna!", "Ay ako ang buwan!")
CARDS = {"c02_n1_01": ("BEN", "12 years old"), "c01_n5_01": ("LEO", "best friend"), "c03_n3_01": ("BISCUIT", "the dog"), "c03_n5_01": ("MIA", "little sister, 6"),
         "c03_n7_01": ("AMÉLIE", "new girl from Paris")}


def overlay(c, shot, u, t, camera):
    p = u / max(shot.duration, 1e-3)
    if shot.id in CARDS:
        name_card(c, *CARDS[shot.id], p)
    a = shot.action
    title = {"twelve_years": "12 YEARS LATER", "bigger": "THEN IT GETS BIGGER", "weekends": "FREE • WEEKENDS ONLY",
             "lessons": "α  β  γ  δ  ε", "mia_sleep": "z z z", "sleep_talk": "“Paka aliiba chipsi zangu…”  (Swahili)"}.get(a)
    if title:
        big_text(c, title, 960, 1045 if a == "weekends" else 170, 64 if len(title) < 30 else 46, "fff3c4")
    if a == "test_write":
        secs = int(p * 240)
        big_text(c, f"{secs // 60}:{secs % 60:02d}", 1700, 150, 80, "fff3c4")
    if a == "forty_times":
        big_text(c, f"x{min(40, 1 + int(p * 40))}", 1650, 200, 110, "f7dc6f")
    if a == "ben_sleep_moon":
        n = 1 + int(p * len(MOON))
        for j in range(min(n, len(MOON))):
            big_text(c, MOON[j], 330 + (j % 3) * 630, 150 + (j // 3) * 95, 40, "fff3c4")
    if a == "moon_swahili" and p > .15:
        px, py = CM.world_to_screen(camera, 820, F - HEIGHT["MIA"] * .88)
        bx, by = I.clamp(px + 360, 310, 1610), I.clamp(py - 170, 100, 900)
        I.bubble(c, "Mimi ni mwezi!", 3, bx, by, (px + 50, py - 10), (u - .15 * shot.duration) * 30, 40, 475)
        lang_tag(c, "in Swahili", bx, by)
    if shot.stage == "studio":
        studio_overlay(c, shot.action, p)
    if shot.action in ("everyone_calls", "mic_push", "cameras_off", "pier_crowd"):
        live_bar(c, "LIVE • LOW TIDE IN 1:58")
    if shot.action in ("boat_nets", "bell_ring", "countdown", "calf_turns"):
        left = {"boat_nets": 90, "bell_ring": 60, "countdown": 30, "calf_turns": 12}[shot.action] - int(p * 8)
        live_bar(c, f"LOW TIDE IN 0:{max(0, left):02d}" if left < 60 else f"LOW TIDE IN 1:{left - 60:02d}")
    if shot.action == "freeze":
        a = I.clamp((p - .55) / .1)
        c.set_source_rgba(1, 1, 1, .5 * a * (1 - I.clamp((p - .8) / .2)))
        c.paint()
        if p > .6:
            big_text(c, "◀◀  12 YEARS EARLIER", 960, 540, 70, "ffffff")
    if shot.action.startswith("flash_"):
        a = 1 - I.clamp(p * 6)
        c.set_source_rgba(1, 1, 1, .7 * a); c.paint()


def move(cam, shot, u):
    p = u / max(shot.duration, 1e-3)
    if shot.action in ("scream_close", "flash_whale", "mother_sings"):
        cam = CM.handheld(cam, u, 10)
    if shot.action == "freeze" and p > .55:
        cam = CM.shake(cam, u, .6 * shot.duration, 20, .4)
    return cam
