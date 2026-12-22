"""Sound data for filmkit audio — "What If You Had Infinite IQ on a Deserted Island?" (isC1 2026-12-21, adapted from
loser/audio_cfg.py). Recordings: sfx_library/island = links to the loser/ninjavalley categories (all CC0, real-sfx).

Shots are written by two builders (C1 c01–c04, C2 c05–c08), so both tables work by MATCHING instead of exact keys:
  CUES.get(action) → the exact entry if there is one, else the sounds of every KEYWORD found in the action name
                     (e.g. "c03_zip_tank" → zip; "c02_engine_boom" → engine + boom). At most one sound per action.
  BED.get(stage)   → the bed of the set name before ':' or '+' ("ferry:storm" → ferry:storm, else ferry).
Rules: no pour sounds (owner); crowd beds very quiet; the genius "click" (shimmer + pop) is the film's signature sound
and plays on every invention beat (action names containing "genius" or "invent").
Pairs: (category, fraction of the shot, seconds); a NEGATIVE fraction = seconds from the shot start (is_action rule).
"""
import re

# ── keyword → sounds ────────────────────────────────────────────────────────────────────────────────────────────────
KEYWORDS = [
    ("genius", [("shimmer", .05, 1.0)]),
    ("invent", [("shimmer", .05, 1.0)]),
    ("impact", [("whoosh", .0, .4), ("hit", .05, .5)]),
    ("boom", [("metalcrash", .1, .8), ("thunder", .12, 1.6)]),
    ("explode", [("metalcrash", .1, .8), ("thunder", .12, 1.6)]),
    ("erupt", [("thunder", .05, 2.0), ("stomp", .1, .6)]),
    ("volcano", [("thunder", .1, 1.5)]),
    ("rock", [("whoosh", .2, .8), ("stomp", .6, .5)]),
    ("lava", [("storm", .0, 2.0)]),
    ("rewind", [("whoosh", .1, 1.0)]),
    ("whoosh", [("whoosh", .2, .8)]),
    ("engine", [("engine", .0, 2.0)]),
    ("manual", [("paper", .3, .5)]),
    ("page", [("paper", .3, .5)]),
    ("selfie", [("camera", .4, .3)]),
    ("dolphin", [("splash", .3, .8)]),
    ("crisp", [("squelch", .4, .3)]),
    ("lightning", [("thunder", .05, 1.6)]),
    ("storm", [("storm", .0, 2.0)]),
    ("rain", [("rain", .0, 2.0)]),
    ("jacket", [("swish", .3, .4)]),
    ("tilt", [("metalcreak", .2, 1.2)]),
    ("wave", [("splash", .3, .8)]),
    ("splash", [("splash", .3, .8)]),
    ("wreck", [("metalcreak", .2, 1.2)]),
    ("glasses", [("pop", .4, .2)]),
    ("fire", [("whoosh", .4, .6)]),
    ("still", [("pop", .5, .2)]),
    ("drop", [("pop", .5, .2)]),
    ("crab", [("swish", .2, .3)]),
    ("bell", [("bell", .3, .8)]),
    ("tree", [("wind", .1, 1.5)]),
    ("windmill", [("wind", .0, 1.6), ("metalcreak", .3, .8)]),
    ("bulb", [("pop", .3, .2), ("chime", .35, .6)]),
    ("parrot", [("birds", .2, 1.2)]),
    ("zip", [("whoosh", .1, 1.0), ("metalcreak", .2, 1.0)]),
    ("scream", [("crowdscream", .1, 1.0)]),
    ("shower", [("waterfall", .0, 1.5)]),
    ("ice", [("chime", .4, .6)]),
    ("bike", [("bamboo", .1, 1.0)]),
    ("crown", [("chime", .4, 1.0), ("applause", .45, 1.4)]),
    ("cheer", [("crowdcheer", .0, 2.0)]),
    ("clap", [("applause", .1, 1.5)]),
    ("map", [("paper", .3, .5)]),
    ("smoke", [("wind", .1, 1.5)]),
    ("dam", [("stomp", .3, .5), ("stream", .0, 1.6)]),
    ("log", [("stomp", .4, .5)]),
    ("river", [("stream", .0, 2.0)]),
    ("fish", [("splash", .3, .3)]),
    ("tomato", [("swish", .4, .3)]),
    ("chair", [("bamboo", .3, .5)]),
    ("scratch", [("broom", .2, .6)]),
    ("radio", [("tvstatic", .1, .8)]),
    ("cone", [("buzzer", .2, .4)]),
    ("dance", [("festivalcrowd", .0, 2.0)]),
    ("cinema", [("festivalcrowd", .0, 1.5)]),
    ("fold", [("paper", .3, .6)]),
    ("paper", [("paper", .3, .6)]),
    ("flood", [("waterfall", .0, 2.0)]),
    ("burst", [("metalcrash", .1, .6), ("waterfall", .15, 2.0)]),
    ("raft", [("splash", .4, .6)]),
    ("boat", [("splash", .4, .6)]),
    ("ship", [("truckhorn", .2, 1.5)]),
    ("hug", [("shimmer", .3, 1.2)]),
    ("count", [("heartbeat", .0, 1.5)]),
    ("walk", [("snowsteps", .1, 1.0)]),
    ("run", [("snowsteps", .0, 1.2)]),
    ("thump", [("heartbeat", .2, .8)]),
]

EXACT = {
    # c01 cold open
    "c01_wide": [("thunder", .1, 1.8), ("crowdscream", .3, 1.2)],
    "c01_faces": [("heartbeat", .1, 1.2)],
    "c01_eyes_genius": [("shimmer", .05, 1.2), ("pop", .1, .2)],
    "c01_title_ninety": [("heartbeat", .05, 1.2)],
    # c02 — the left engine
    "c02_ben_lying": [],
    "c02_teacher_cry": [("laugh", .3, .8)],
    # c03 — Tank's "Again!" is the scream's echo
    "c03_tank_again": [("crowdcheer", .2, 1.0)],
    # c04 — quiet valley
    "c04_kai_pocket": [],
    "c04_kai_chair": [],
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
        return out[:1] if out else (default if default is not None else [])


CUES = _Cues(EXACT)

# ── beds ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
_BEDS = {
    "ferry": ("engine", "breeze"), "ferry:storm": ("storm", "rain"), "ferry_rail": ("breeze", "birds"),
    "beach": ("breeze", "birds"), "beach:dusk": ("breeze",), "camp": ("breeze", "birds"), "camp:dusk": ("breeze",),
    "climax": ("storm",), "volcano": ("breeze", "birds"), "volcano:red": ("storm",), "volcano:erupt": ("storm",),
    "zipline": ("wind", "birds"), "zipline:red": ("storm",), "sea_escape": ("storm",), "rescue_ship": ("breeze",),
    "treehouse": ("birds", "breeze"), "treehouse_view": ("breeze",), "jungle_path": ("birds",),
    "jungle_path:night": ("breeze",), "windmill": ("wind", "birds"), "windmill:dusk": ("wind",),
    "radio": ("wind", "birds"), "radio:dusk": ("wind",), "kai": ("stream", "birds"), "kai:night": ("stream",),
    "dam": ("stream", "birds"), "dam:red": ("storm",),
    "bencity": ("chatter", "birds"), "bencity:dusk": ("chatter",), "bencity:night": ("breeze",),
    "tv_studio": ("studio",), "school_hall": ("chatter",), "roof_garden": ("street", "birds"), "classroom": ("schoolyard",),
}


class _Bed(dict):
    def get(self, stage, default=()):
        base = re.split(r"[+]", stage or "")[0]
        name = re.split(r"[:+]", stage or "")[0]
        return dict.get(self, stage) or dict.get(self, base) or dict.get(self, name, default)


BED = _Bed(_BEDS)
BED_FILE = {}
BED_LEVEL = {"crowdcheer": .35, "chatter": .3, "festivalcrowd": .35, "schoolyard": .35, "street": .5, "studio": .5,
             "engine": .35, "storm": .55, "rain": .5, "stream": .45, "wind": .45}

# isD: one foreground recording per action. Beds cover holds and reaction shots.
# Use the harbor field recording for beach ambience, with no new library links.
BED_FILE["breeze"] = ("195877", "../language/waves")
for stage, tracks in list(BED.items()):
    if stage.split(":")[0] not in {"beach","camp","ferry","ferry_rail","rescue_ship"}:
        BED[stage] = tuple("wind" if x=="breeze" else x for x in tracks)
for tracks in BED.values():
    for name in tracks:
        BED_LEVEL[name] = min(.28, BED_LEVEL.get(name, .28))
GAINS = dict(crowdcheer=.009, festivalcrowd=.008, cheer=.009, crowdscream=.012,
             thunder=.023, tvstatic=.013, truckhorn=.015, waterfall=.018, snowsteps=.012)
for category, actions in {
    "shimmer":"sleep arcs twice amazing city_flash tally_genius math solve predict idea",
    "thunder":"rumble erupt_impact hatch_rumble worse mountain shake rise",
    "whoosh":"rock rewind zip_ride zip_scream zip zip2 fast",
    "gatecreak":"raft chair_detail windmill_seat dip lift hold",
    "camera":"deck_selfie nobody_selfie",
    "paper":"rosie_fold rosie_keep fourteen mia_map manual plan paper forgot anything give dot open slow crease finish model fold gift crooked keep closed",
    "snowsteps":"jackets_grab rosie_walk valley_walk dam_carry away depart roll step stay",
    "swish":"give_jacket grab tools scratch_close scratch scratches chalk rule team crown bail",
    "splash":"omar_dolphins storm_tilt lake_rise fish steer leave watch bro",
    "birds":"parrot_bulb morning_beach island",
    "metalcrash":"engine_boom burst",
    "metalcreak":"windmill_build windmill_invent omar_pedal ride wheel",
    "bell":"crab_bell",
    "bamboo":"still_build dam_invent treehouse_invent kai_chair chair",
    "tvstatic":"radio coil answer bad",
    "crowdcheer":"city_invent cheer dance joy fun",
    "waterfall":"flood valley",
    "heartbeat":"clock thirty short cant hurt truth",
    "chime":"bulb ice ice_close ice_night time",
    "pop":"still_drops kai_pick kai_pocket coconut",
    "wind":"lava smoke_mid smoke_zoom",
    "truckhorn":"ship",
    "laugh":"laugh",
    "squelch":"omar_crisps eat",
}.items():
    for chapter in range(1,9):
        for action in actions.split():
            CUES[f"c{chapter:02}_{action}"] = [(category,.16,.85)]
for action, category, offset in [
    ("c01_erupt_impact","thunder",.22), ("c01_eyes_genius","shimmer",.25),
    ("c01_iq_impact","shimmer",1.), ("c03_fire_focus_genius","whoosh",.75),
    ("c03_crab_bell","bell",.55), ("c03_treehouse_invent","shimmer",.9),
    ("c03_windmill_invent","metalcreak",.45), ("c03_city_invent","crowdcheer",.12),
]:
    import json
    from pathlib import Path
    rows = json.loads((Path(__file__).parent/"out/d/shots.json").read_text())
    shot = next(s for s in rows if s["action"]==action)
    CUES[action] = [(category, min(.95,offset*30/(shot["stop"]-shot["start"])),1.)]

# isD: pin individual CC0 source files where the stock category rotates unrelated sounds.
BED_FILE["schoolyard"] = ("479539", "schoolyard")
BED_FILE["storm"] = ("554136", "storm")
_local = "../../longform25/island/tools_d/sfx/"
for category, level, actions in [
    (_local+"rumble", .021, "c01_rumble c02_hatch_rumble c04_worse c06_shake c07_mountain c07_rise"),
    (_local+"crash", .024, "c01_erupt_impact c02_engine_boom c07_burst"),
    (_local+"hiss", .011, "c03_omar_fire c03_fire_warm c07_lava c07_rock"),
    ("thunder", .012, "c03_crab_bell"),  # 807391 is a finger snap, used for the claw
    ("bamboo", .017, "c05_tools c03_zip_tank_ready c06_wheel"),
    ("splash", .015, "c05_shell c07_bail c07_hit"),
    ("paper", .015, "c06_found c06_book c08_map c08_route"),
    ("swish", .011, "c05_sand c05_plan c08_chalk c08_rule"),
    ("shimmer", .019, "c02_count_genius c03_still_genius"),
    ("tvstatic", .011, "c08_tv"),
    ("whoosh", .016, "c03_zip_hill c07_again"),
    ("snowsteps", .009, "c06_arrive c07_getin"),
]:
    GAINS[category] = level
    for action in actions.split():
        CUES[action] = [(category,.16,.95)]
CUES["c03_crab_bell"].append(("bell",.54,.75))
for action in ("c03_mia_rock","c06_city","c08_wave","c02_teacher_cry","c07_still"):
    CUES[action] = []
