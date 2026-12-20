"""Sound data for filmkit audio — "What If You Got 10x Stronger Every Time You Lost?" (lead, 2026-12-20).
Recordings: sfx_library/loser (folder links to ninjavalley categories + loser-only ones: punch, boxbell, sneeze,
eggcrack, metalcreak, thump, bubble, splat, squelch). All CC0 (real-sfx skill).

Shots are still being written by three builders, so both tables work by MATCHING instead of exact keys:
  CUES.get(action) → the exact entry if there is one, else the sounds of every KEYWORD found in the action name
                     (e.g. "cx_punch_lands" → punch; "c03_hotdog_bite" → squelch). One sound per visible action.
  BED.get(stage)   → the bed of the set name before ':' or '+' ("arena:night+nocube" → arena).
Rules: no pour sounds (owner); crowd beds very quiet; homes = synthesised roomtone; the "thump" (power gain) is the
film's signature sound and must be heard on every ×10.
"""
import re

# ── keyword → sounds (category, fraction of shot, seconds) ──────────────────────────────────────────────────────
KEYWORDS = [
    ("thump", [("thump", .2, 1.6), ("heartbeat", .22, .8)]),
    ("punch", [("whoosh", .25, .4), ("punch", .4, .6)]),
    ("contact", [("punch", .3, .6)]),
    ("tap", [("pop", .35, .2), ("whoosh", .45, .6)]),
    ("slide", [("skid", .2, 1.0)]),
    ("stool", [("bodyfall", .4, .4)]),
    ("roar", [("crowdgasp", .3, 1.2)]),
    ("knuckle", [("boltsnap", .3, .3), ("boltsnap", .5, .3)]),
    ("stomp", [("stomp", .3, .5)]),
    ("crack", [("stomp", .25, .5), ("glassbreak", .3, .4)]),
    ("flex", [("whoosh", .3, .5)]),
    ("dash", [("whoosh", .2, .5)]),
    ("carry", [("snowsteps", .1, 1.2), ("metalcreak", .5, .8)]),
    ("car", [("cardoor", .5, .4)]),
    ("bell", [("boxbell", .05, 1.5)]),
    ("snap", [("metalcreak", .1, 1.0), ("boltsnap", .4, .3)]),
    ("fall", [("whoosh", .2, 1.0)]),
    ("catch", [("catch", .3, .4), ("stomp", .32, .5)]),
    ("cube", [("metalcreak", .2, 1.0)]),
    ("cheer", [("crowdcheer", .0, 2.0)]),
    ("hush", []),
    ("jump", [("whoosh", .3, .6)]),
    ("toothpaste", [("squelch", .3, .3), ("glassbreak", .5, .3), ("splash", .75, .8)]),
    ("fridge", [("door", .3, .4), ("metalcrash", .5, .4)]),
    ("sneeze", [("sneeze", .2, .9), ("wind", .35, 1.5)]),
    ("egg", [("eggcrack", .4, .5)]),
    ("cake", [("splat", .45, .4), ("laugh", .55, 1.0)]),
    ("bubble", [("bubble", .5, .4)]),
    ("frisbee", [("whoosh", .3, 1.2)]),
    ("bus", [("engine", .0, 2.0)]),
    ("hotdog", [("squelch", .4, .3)]),
    ("limbo", [("bodyfall", .5, .4)]),
    ("boxing", [("boxbell", .0, 1.5)]),
    ("knit", [("keys", .1, .6), ("keys", .5, .6)]),
    ("stone", [("whoosh", .3, 1.2)]),
    ("glass", [("chime", .3, 1.0)]),
    ("bird", [("chime", .3, 1.0)]),
    ("hug", [("shimmer", .3, 1.2)]),
    ("feather", [("shimmer", .3, 1.0)]),
    ("watch", [("phonebuzz", .4, .3)]),
    ("counter", [("phonebuzz", .4, .3)]),
    ("kick", [("kick", .45, .3)]),
    ("whistle", [("whistle", .1, .8)]),
    ("goal", [("crowdcheer", .2, 1.5)]),
    ("bingo", [("bell", .5, .6)]),
    ("tv", [("tvstatic", .0, .3), ("studio", .05, 1.5)]),
    ("news", [("studio", .0, 1.5)]),
    ("live", [("studio", .0, 1.5)]),
    ("laugh", [("laugh", .2, 1.0)]),
    ("door", [("door", .3, .4)]),
    ("walk", [("snowsteps", .1, 1.0)]),
    ("cat", [("meow", .3, .6)]),
    ("dog", [("meow", .3, .6)]),
    ("oak", [("wind", .2, 1.5)]),
    ("tree", [("wind", .2, 1.5)]),
    ("wave", [("whoosh", .2, 1.0)]),
    ("ripple", [("whoosh", .2, 1.0), ("stomp", .5, .5)]),
    ("tent", [("metalcreak", .4, .8)]),
    ("beam", [("metalcrash", .4, .5)]),
    ("scarecrow", [("swish", .3, .4)]),
]

EXACT = {
    # loD: specific action timings and false keyword matches
    "c03_sneeze_hold": [],
    "c03_thump4": [("sneeze", .04, .65), ("thump", .4, 1.6), ("heartbeat", .42, .8)],
    "c03_oak": [("sneeze", .15, .6), ("wind", .22, 1.6)],
    "c04_bingo_talk": [],
    "c04_bingo": [("bell", .1, .5), ("thump", .434, 1.6), ("heartbeat", .45, .8)],
    "c04_skip": [("splash", .21, .25), ("splash", .47, .25)],
    "c05_pen_kap": [("kick", .35, .3)],
    "c05_net": [("hit", .28, .3)],
    "c05_soft_kick": [("kick", .3, .3)],
    "c06_pim_catch": [("shimmer", .35, .75)],
    "c06_bubble_macro": [],
    "c06_hug_coming": [],
    "cx_tap": [("swish", .4, .35)],
    "cx_gold": [("chime", .67, 1.)],
    "cx_goal": [("kick", .1, .3), ("crowdcheer", .3, 1.5)],
    "cx_pin": [("hit", .24, .3)],
    "cx_ten": [("phonebuzz", .4, .35)],
    "cx_thump": [("thump", .44, 1.6), ("heartbeat", .46, .8)],
    "c01_land": [("punch", 0., .6)],
    "c01_flinch": [("crowdgasp", .12, .8)],
    "c01_rewind": [("whoosh", .15, 1.)],
    "c02_pin": [("hit", .45, .3)],
    "c02_egg_race": [("starter", 0., .3)],
    "c02_egg_wins": [("bounce", .4, .3)],
    "c02_dog_sits": [("bodyfall", .5, .35)],
    "c02_dog_bored": [],
    "c02_squeeze": [("squelch", .3, .4)],
    "c02_hole": [("glassbreak", .1, .4)],
    "c02_pool": [("splash", .45, .75)],
    "c02_door_hand": [],
    "c02_rosie_door": [],
    "c02_car_lift": [("metalcreak", .25, 1.)],
    "c02_keys": [("keys", .4, .5)],
    "c03_bus_lift": [("metalcreak", .2, 1.)],
    "c03_bus_carry": [("stomp", .25, .5), ("stomp", .68, .5)],
    "c03_throw": [("whoosh", .35, .8)],
    "c03_dog_night": [("breeze", .1, 1.)],
    "c03_tank_cake": [("squelch", .4, .35)],
    "c03_surrender": [("thump", .55, 1.6), ("heartbeat", .57, .8)],
    "c03_limbo_wide": [],
    "c03_bar_hit": [("hit", .4, .3), ("thump", .55, 1.6), ("heartbeat", .57, .8)],
    "c03_catch": [("catch", .3, .4), ("thump", .5, 1.6), ("heartbeat", .52, .8)],
    "c04_cat_dog": [("meow", .3, .5)],
    "c04_dog_run": [("swish", .2, .4)],
    "c04_flick": [("swish", .4, .45)],
    "c04_crack": [("boltsnap", .45, .35)],
    "c04_stamp": [("stomp", .42, .6)],
    "c04_cake_fly": [("whoosh", .25, .55)],
    "c04_groom": [("splat", .25, .4)],
    "c05_look_goal": [],
    "c05_keeper_catch": [("catch", .3, .4), ("thump", .5, 1.6), ("heartbeat", .52, .8)],
    "c05_wild": [("crowdcheer", 0., 1.6)],
    "c06_handle_off": [("boltsnap", .4, .3)],
    "c06_spoon_fold": [("metalcreak", .3, .5)],
    "c06_dad_egg": [],
    "c06_crack": [("eggcrack", .35, .35)],
    "c06_crack_faces": [],
    "c06_first_pop": [("pop", .5, .2)],
    "c06_pops_day": [("pop", .25, .2), ("pop", .65, .2)],
    "c06_pops_dusk": [("pop", .4, .2)],
    "c06_bubble_stays": [("shimmer", .35, 1.)],
    "cx_cube_save": [("metalcreak", .2, 1.)],
    "cx_reset": [("phonebuzz", .3, .35)],
    "cx_clap": [("applause", .1, 1.)],
    # c07 (Codex, shots_c07.py: action = "cx_" + beat name)
    "cx_news": [("studio", .0, 1.5)],
    "cx_live": [("studio", .0, 1.2), ("crowdcheer", .3, 1.5)],
    "cx_wind": [("wind", .0, 1.5)],
    "cx_ready": [("heartbeat", .2, 1.0)],
    "cx_power": [("shimmer", .1, 1.0)],
    "cx_hair": [("breeze", .2, .8)],
    "cx_drop": [("heartbeat", .2, 1.0)],
    "cx_tear": [("metalcreak", .1, 1.2), ("boltsnap", .5, .3)],
    "cx_danger": [("crowdscream", .1, 1.5)],
    "cx_call": [],
    "cx_memory": [("bubble", .4, .4), ("shimmer", .2, 1.2)],
    "cx_trapped": [("crowdscream", .0, 1.2)],
    "cx_strain": [("metalcreak", .2, 1.5)],
    "cx_steps": [("snowsteps", .1, 1.0)],
    "cx_return": [("snowsteps", .1, 1.0)],
    "cx_pull": [("swish", .3, .4)],
    "cx_last": [("swish", .3, .4)],
    "cx_clear": [],
    "cx_lower": [("stomp", .7, .5)],
    "cx_hush": [],
    "cx_cheers": [("crowdcheer", .0, 2.0)],
    "cx_roars": [("crowdcheer", .0, 2.0), ("applause", .2, 1.5)],
    "cx_offer": [],
    "cx_sister": [],
    "cx_friend": [],
    "cx_hands": [],
    "cx_refuse": [],
    "cx_finger": [("pop", .35, .2)],
    "cx_plan": [],
    "cx_carry": [("snowsteps", .1, 1.2), ("metalcreak", .5, .8)],
    "cx_crack": [("stomp", .25, .5), ("glassbreak", .3, .4), ("crowdgasp", .4, 1.0)],
    "cx_roar": [("crowdgasp", .3, 1.2), ("stomp", .2, .5)],
}


class _Cues(dict):
    def get(self, action, default=None):
        if action in self:
            return dict.__getitem__(self, action)
        a = (action or "").lower()
        out = []
        for key, sounds in KEYWORDS:
            if re.search(r"(^|_)" + key, a):
                out += sounds
                if len(out) >= 3:
                    break
        return out[:3] if out else (default if default is not None else [])


CUES = _Cues(EXACT)

# ── beds ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
_BEDS = {
    "arena": ("arenacheer",), "stadium": ("crowdcheer", "breeze"), "boxing_club": ("roomtone",),
    "news_desk": ("studio",), "kitchen": ("roomtone",), "bathroom": ("roomtone",), "hall": ("roomtone",),
    "hallway": ("schoolyard",), "cafeteria": ("cafeteria",), "gym": ("schoolyard",), "school_front": ("schoolyard", "birds"),
    "bingo_hall": ("chatter",), "bus_stop": ("street", "birds"), "main_street": ("street", "birds"),
    "shop_window": ("street",), "driveway": ("birds", "breeze"), "party_yard": ("birds", "chatter"),
    "egg_race": ("birds", "chatter"), "musical_chairs": ("chatter",), "park": ("birds", "breeze"),
    "oak": ("birds", "breeze"), "lake": ("stream", "breeze"), "night_yard": ("breeze",),
}


class _Bed(dict):
    def get(self, stage, default=()):
        base = re.split(r"[:+]", stage or "")[0]
        return dict.get(self, stage) or dict.get(self, base, default)


BED = _Bed(_BEDS)
BED_FILE = {}
BED_LEVEL = {"arenacheer": .35, "crowdcheer": .35, "chatter": .35, "cafeteria": .35, "schoolyard": .35,
             "street": .5, "studio": .5}
