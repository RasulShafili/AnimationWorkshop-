"""Sound data for filmkit audio. Recordings: sfx_library/ninjavalley/<category>/*.mp3|wav (CC0, real-sfx skill;
most categories are symlinks to ../hidden, new ones: bamboo bell birds bodyfall breeze broom catch chime festivalcrowd
fireworks gatecreak hit snowsteps splash starter stream tvstatic waterfall street).
CUES: shot action → [(category, fraction of shot, [seconds])]. The action names below are the vocabulary for
shots_*.py — use them as the beat `action` so each visible action gets its sound (rename here if a shot renames).
BED: shot stage → up to 3 ambience layers (loudest first). Valley = soft breeze + water + birds; homes = roomtone
(synthesised, no pouring); no pour sounds anywhere (owner rule)."""

CUES = {
    # c01 hook — kitchen, 7 a.m.
    "beard_entrance": [("snowsteps", .05, .6), ("shimmer", .3, 1.0)],
    "cereal_drop": [("paper", .1, .5), ("swish", .3, .3), ("swish", .45, .3), ("swish", .6, .3)],
    "flakes_caught": [("catch", .2, .3), ("shimmer", .55, .8)],
    "rosie_shout": [("plate", .2, .3)],
    "gate_glow_wide": [("chime", .1, 2.5), ("whoosh", .5, 1.0)],
    "tv_leo_ff": [("tvstatic", .0, .5), ("studio", .05, 1.5)],
    "hana_sweep_ff": [("breeze", .0, 2.0)],               # v2: Jun leans on his staff (no broom)
    "gate_storm_ff": [("whoosh", .0, 1.2), ("drone", .1, 2.5), ("chime", .5, 1.5)],
    # c02 the night before
    "egg_race": [("starter", .05, .6), ("schoolyard", .0, 2.0), ("bounce", .55, .3)],
    "egg_rolls": [("bounce", .2, .3), ("bounce", .45, .3)],
    "jar_strain": [("keys", .2, .5)],
    "jar_pop": [("pop", .35, .3), ("phonebuzz", .6, .3)],
    "locker_bonk": [("metalcrash", .45, .5), ("stomp", .5, .3)],
    "birthday_cake": [("confetti", .1, .6), ("applause", .2, 1.2)],
    "bracelet_tie": [("chime", .5, .8)],
    "gate_glows_window": [("chime", .2, 2.0)],
    "petals_snow": [("breeze", .0, 2.5)],
    "omar_phone": [("phonebuzz", .02, .6)],
    "ben_sneaks_out": [("door", .1, .5), ("snowsteps", .3, 1.5)],
    # c03 the valley
    "gate_step_through": [("gatecreak", .05, 1.5), ("whoosh", .35, 1.0), ("chime", .45, 2.0)],
    "valley_reveal": [("shimmer", .1, 1.5)],
    "hana_broom": [("snowsteps", .2, .6)],
    "robe_handover": [("paper", .3, .5)],
    "falls_in_pond": [("whoosh", .1, .4), ("splash", .4, 1.0)],
    "falls_in_pond_x3": [("splash", .15, .8), ("splash", .45, .8), ("splash", .75, .8)],
    "petal_catch": [("catch", .55, .3), ("shimmer", .6, 1.0)],
    "hana_nod": [("bell", .3, 1.2)],
    "bamboo_plant": [("bamboo", .3, .6)],
    "bamboo_jump": [("whoosh", .25, .6), ("stomp", .7, .3)],
    "bamboo_forest_jump": [("whoosh", .15, .8), ("bamboo", .5, .5), ("whoosh", .6, .8)],
    "water_run": [("splash", .1, .4), ("splash", .3, .4), ("splash", .5, .4), ("splash", .7, .4)],
    "boulder_lift": [("stomp", .2, .6), ("drone", .3, 2.0)],
    "waterfall_split": [("whoosh", .35, 1.0), ("splash", .4, 1.2), ("shimmer", .55, 1.5)],
    "hair_cut": [("swish", .40, .3)],
    "memory_blur": [("drone", .0, 3.0)],
    "sash_tie": [("paper", .2, .5), ("bell", .6, 1.5)],
    "gate_points": [("chime", .4, 2.0)],
    "training_pushup": [("stomp", .3, .2), ("stomp", .6, .2)],
    "meditate": [("bell", .2, 2.0)],
    # c04 back home
    "garden_morning": [("snowsteps", .1, 1.5), ("gatecreak", .02, 1.0)],
    "haircut_backyard": [("swish", .2, .4), ("swish", .45, .4), ("paper", .7, .6)],
    "dog_in_bag": [("paper", .3, .8)],
    "jar_easy": [("pop", .3, .3)],
    "sprint_win": [("starter", .05, .6), ("whoosh", .12, .6), ("crowdcheer", .3, 2.0)],
    "dodgeball_catch": [("whistle", .02, .5), ("catch", .3, .2), ("catch", .4, .2), ("catch", .5, .2),
                        ("catch", .6, .2), ("catch", .7, .2)],
    "dodgeball_handback": [("bounce", .3, .3), ("bounce", .5, .3)],
    "girls_wave": [("chatter", .0, 2.0)],
    "window_cleaner_slip": [("metalcrash", .1, .5), ("crowdscream", .2, 1.5)],
    "wall_run": [("whoosh", .0, .8), ("glassbreak", .0, .1), ("stomp", .3, .2), ("stomp", .45, .2),
                 ("stomp", .6, .2), ("whoosh", .7, .8)],
    "catch_person": [("catch", .45, .4), ("crowdcheer", .55, 2.0)],
    "phone_film": [("camera", .2, .4)],
    "views_counter": [("pop", .2, .3), ("pop", .45, .3), ("pop", .7, .3)],
    "tv_news": [("tvstatic", .0, .4), ("studio", .02, 1.5)],
    # c05 the turn
    "leo_intro": [("arenacheer", .1, 2.0)],
    "leo_dojo_small": [("kick", .4, .4)],
    "maya_waves": [("crowdcheer", .1, 1.5)],
    "bows": [("swish", .3, .3), ("swish", .45, .2)],
    "fight_bell": [("bell", .2, 1.5), ("arenacheer", .3, 1.5)],
    "block_and_fall": [("bodyfall", .55, .8), ("boltsnap", .60, .3)],      # v2: block at .15 (nv_action, slow-mo)
    "crowd_silent": [("crowdgasp", .02, 1.2)],
    "leo_stretcher": [("crowdgasp", .1, 1.0)],
    # c06 cost
    "comments_flood": [("phonebuzz", .1, .4), ("phonebuzz", .4, .4), ("phonebuzz", .7, .4)],
    "gate_second_night": [("gatecreak", .1, 1.2), ("whoosh", .4, 1.0)],
    "hana_ignores": [],
    "mountain_alone": [("wind", .0, 3.0)],
    "omar_cups_down": [("snowsteps", .2, 1.2), ("plate", .5, .3)],
    "omar_walks_home": [("snowsteps", .1, 2.5)],
    "candles_lit": [("pop", .4, .3)],
    "roof_practice": [("swish", .2, .3), ("swish", .5, .3), ("stomp", .75, .3)],
    "ladder_climb": [("stomp", .2, .2), ("stomp", .4, .2), ("stomp", .6, .2)],
    "bracelet_gone": [("drone", .0, 2.5)],
    "cake_frozen": [("wind", .0, 2.5)],
    "bracelet_snaps": [("boltsnap", .45, .4)],
    # c07 low point → climax
    "festival_wide": [("fireworks", .3, 2.5)],
    "alone_at_gate": [("wind", .0, 3.0)],
    "gate_opens_wide": [("gatecreak", .02, 1.5), ("drone", .1, 3.0), ("whoosh", .3, 1.5)],
    "gate_pulls": [("whoosh", .0, 1.5), ("storm", .05, 3.0), ("metalcrash", .5, .6)],
    "lanterns_tilt": [("whoosh", .1, 1.2), ("crowdscream", .3, 2.0)],
    "shed_tv": [("tvstatic", .0, .5), ("studio", .05, 1.5)],
    "rosie_lamp_post": [("skid", .1, .6), ("metalcrash", .6, .4)],
    "ben_runs_out": [("door", .02, .4), ("snowsteps", .1, 1.5), ("whoosh", .4, .8)],
    "lantern_run": [("whoosh", .1, .6), ("stomp", .3, .2), ("stomp", .5, .2), ("stomp", .7, .2)],
    "cart_stop": [("skid", .05, .6), ("metalcrash", .32, .6)],
    "grandpa_pull": [("skid", .2, .5), ("catch", .55, .3)],
    "hand_grab": [("catch", .3, .3)],
    "name_back": [("chime", .3, 2.0)],
    "carry_home": [("whoosh", .1, 1.0), ("snowsteps", .6, 1.0)],
    "hana_in_gate": [("chime", .1, 1.5)],
    "lanterns_rush": [("whoosh", .0, 1.5), ("whoosh", .4, 1.5), ("storm", .0, 3.0)],
    "years_pour_out": [("shimmer", .05, 2.0), ("whoosh", .3, 1.5)],
    "gate_push": [("stomp", .1, .5), ("gatecreak", .3, 2.0)],
    "omar_arrives": [("snowsteps", .0, 1.0), ("stomp", .5, .4)],
    "gate_closes": [("gatecreak", .1, 1.5), ("stomp", .55, .8), ("shimmer", .6, 1.5)],
    "lanterns_rise": [("crowdcheer", .2, 2.5), ("fireworks", .5, 2.5)],
    # c08 now
    "gate_check": [("snowsteps", .1, 1.0)],
    "egg_race_again": [("starter", .05, .6), ("bounce", .5, .3)],
    "truth_on_camera": [("camera", .1, .4)],
    "mop_floor": [("broom", .1, 2.0)],
    "leo_wins": [("arenacheer", .1, 2.5)],
    "karate_lesson": [("kick", .3, .4), ("bodyfall", .6, .6)],
    "ears_red": [("laugh", .3, 1.2)],
    "new_bracelet": [("chime", .4, 1.5)],
    "cereal_spill_floor": [("paper", .1, .4), ("pop", .35, .2), ("pop", .45, .2), ("pop", .55, .2)],
}

_bed = {
    # the valley — always spring: soft wind, water, birds
    "valley_wide": ("breeze", "stream", "birds"),
    "waterfall": ("waterfall", "birds", "breeze"),
    "lake": ("breeze", "birds", "stream"),
    "floating_steps": ("breeze", "birds"),
    "bamboo": ("breeze", "birds"),
    "dojo_hut": ("breeze", "birds"),
    "mountain_top": ("wind", "breeze"),            # wind alone dips silent between gusts (reel-qc)
    # home and town (December snow)
    "garden_gate": ("wind", "breeze"),           # wind alone dips silent between gusts (reel-qc)
    "kitchen": ("roomtone",),
    "bedroom": ("roomtone",),
    "main_street": ("street",),
    "school_hallway": ("chatter",),
    "gym": ("schoolyard",),
    "running_track": ("schoolyard",),
    "downtown_tower": ("street",),
    "tower_facade": ("wind", "street"),
    "tv_studio": ("chatter",),
    "roof_night": ("wind",),
    "festival_square": ("festivalcrowd",),
    "leo_dojo": ("roomtone",),
}
_night = {"valley_wide": ("breeze", "stream"), "kitchen": ("roomtone",), "bedroom": ("roomtone",),
          "main_street": ("wind",), "garden_gate": ("wind", "breeze")}
# stage keys: plain set name, "name:night" and "name_night" all work
BED = {**_bed, **{f"{k}{sep}night": _night.get(k, v) for k, v in _bed.items() for sep in (":", "_")}}
BED.update({"garden_gate+closed": ("wind", "breeze"), "garden_gate:night+closed": ("wind", "breeze")})   # c07 end / c08 shut gate (was silent)
BED_FILE = {}
BED_LEVEL = {"chatter": .35, "schoolyard": .4, "festivalcrowd": .4, "street": .6, "wind": .6, "breeze": .8,
             "stream": .55, "birds": .5, "waterfall": .7}
GAINS = {"chime": .018, "bell": .02, "drone": .02, "storm": .02, "fireworks": .016, "broom": .022, "snowsteps": .022,
         "festivalcrowd": .016, "laugh": .02}


# ------------------------------------------------------------------ v2 C3 action pass: every hit in nv_action.HITS gets a
# whoosh just before + the hit (+ a low stomp for big hits); extra flavour per new action shot below.
import nv_action as _AX                                   # noqa: E402
CUES.update({
    "spar_morning": [("breeze", .0, 1.0)],
    "spar_splash": [("splash", .74, 1.0)],
    "staff_fight": [("swish", .10, .3), ("swish", .52, .3)],
    "the_block": [("drone", .44, 1.2)],
    "jun_smiles_sweep": [("swish", .62, .3)],
    "boulder_steps": [("stomp", .10, .3)],
    "truck_stop": [("truckhorn", .02, 1.0), ("skid", .10, 1.6), ("metalcrash", .40, .8), ("crowdgasp", .48, 1.2)],
    "asphalt_crack": [("boltsnap", .12, .4), ("crowdcheer", .55, 2.0)],
    "ice_punch": [("glassbreak", .50, .8), ("stream", .58, 1.4)],
    "peak_run": [("snowsteps", .0, 2.0)],
    "storm_fight": [("storm", .0, 2.6)],
    "lantern_hop": [("stomp", .22, .2), ("stomp", .38, .2), ("stomp", .66, .2), ("stomp", .82, .2)],
})
for _a in _AX.HITS:
    CUES.setdefault(_a, [])
    _have = {(cat, round(f, 2)) for cat, f, *_ in CUES[_a]}
    for _cat, _f, _s in _AX.audio_cues(_a):
        if not any(cat == _cat and abs(f - _f) < .06 for cat, f in _have):
            CUES[_a].append((_cat, _f, _s))
