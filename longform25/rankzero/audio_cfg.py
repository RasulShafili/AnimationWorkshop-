"""Sound data for filmkit audio (rzC1). Shots are written by two builders, so CUES work by KEYWORD in the action name:
  CUES.get(action) → EXACT entry, else the first keyword found at a word start in the action name (one sound per shot).
  BED.get(stage)   → bed of "name:tod", else of "name".
(category in sfx_library/island, fraction of the shot, seconds). Add exact cues with CUES["c05_x"] = [...]. CC0 only."""
import re

KEYWORDS = [
    ("tornado", [("storm", .0, 2.)]), ("climax", [("storm", .0, 2.)]), ("rewind", [("whoosh", .05, 1.)]), ("fire", [("whoosh", .3, .7)]),
    ("flame", [("whoosh", .2, .7)]), ("puff", [("squelch", .4, .3)]), ("spark", [("pop", .4, .2)]), ("flip", [("keys", .3, .5)]),
    ("board", [("chime", .2, .7)]), ("beep", [("phonebuzz", .4, .3)]), ("scan", [("phonebuzz", .4, .3)]), ("sneeze", [("sneeze", .4, .8)]),
    ("window", [("wind", .1, 1.)]), ("ice", [("glassbreak", .2, .5)]), ("drop", [("bodyfall", .5, .5)]), ("fall", [("bodyfall", .5, .5)]),
    ("vending", [("metalcrash", .5, .7)]), ("choc", [("plate", .3, .5)]), ("laugh", [("laugh", .1, 1.5)]), ("goat", [("pop", .4, .3)]),
    ("tape", [("swish", .3, .4)]), ("cape", [("swish", .3, .4)]), ("fold", [("swish", .4, .4)]), ("berry", [("shimmer", .2, 1.)]),
    ("fly", [("whoosh", .2, .8)]), ("loop", [("whoosh", .2, .9)]), ("dive", [("whoosh", .1, 1.)]), ("bus", [("metalcreak", .3, .8)]),
    ("kit", [("pop", .3, .3)]), ("duck", [("squelch", .4, .3)]), ("door", [("door", .2, .6)]), ("phone", [("camera", .3, .3)]),
    ("map", [("paper", .3, .5)]), ("note", [("paper", .3, .5)]), ("write", [("paper", .2, .7)]), ("castle", [("bounce", .3, .7)]),
    ("bounce", [("bounce", .3, .7)]), ("clap", [("applause", .1, 1.5)]), ("cheer", [("crowdcheer", .0, 1.5)]), ("run", [("snowsteps", .0, 1.)]),
    ("walk", [("snowsteps", .1, 1.)]), ("panic", [("crowdscream", .0, 1.4)]), ("hug", [("shimmer", .3, 1.)]), ("cast", [("heartbeat", .2, .8)]),
    ("breath", [("heartbeat", .1, 1.2)]),
]
# lead 2026-12-22: exact cues so every visible action is heard (fire / steam / pump = Freesound CC0, see the .json beside each file)
def _c(text):
    out = {}
    for row in text.strip().splitlines():
        name, *cues = row.split()
        out[name] = [(c.split(",")[0], float(c.split(",")[1]), float(c.split(",")[2])) for c in cues]
    return out


EXACT = _c("""
c01_climax_wide fireburst,0,1.8 crowdscream,.1,1.4
c01_panic_run snowsteps,0,1.6
c01_feet snowsteps,0,1.4
c01_flames_stop steamhiss,.2,1.2
c01_tilt_up fireburst,.2,1.3
c01_blaze_eye gasp,.2,.6
c01_rosie_air whoosh,.1,.8
c01_hero_day fireworks,.1,1.4
c01_climax_matters fireburst,0,1.5
c02_sky_kids whoosh,.1,.8 whoosh,.6,.8
c02_bus_selfie metalcreak,.1,.8 camera,.6,.3
c02_flying_fire whoosh,.1,.8 fireburst,.55,.7
c02_goat_poof squelch,.3,.3
c02_goat_gallop snowsteps,0,1.4
c02_board_blaze chime,.2,.7
c02_scan_gate phonebuzz,.3,.3 buzzer,.65,.5
c02_circle snowsteps,.1,1.2
c02_power_dies steamhiss,.4,.6
c02_flier_drop bodyfall,.6,.5
c02_lunch_alone plate,.4,.5
c02_omar_comes snowsteps,.1,1.2
c02_lobes_glow shimmer,.3,.9
c02_lobes_dark squelch,.4,.3
c02_rosie_star whoosh,.3,.8 shimmer,.55,1
c02_dinner_ask plate,.25,.4
c02_dinner_selfish plate,.4,.5
c02_little_float shimmer,.2,1
c02_little_hug heartbeat,.4,.9
c02_little_fall whoosh,.1,.6 bodyfall,.6,.5
c02_write_sorry paper,.1,1
c02_three_metres snowsteps,.2,1.6
c02_calendar paper,.4,.5
c03_kit_in snowsteps,0,1 thump,.6,.5
c03_kit_open pop,.2,.3 swish,.5,.4 metalcreak,.7,.4
c03_june snowsteps,.1,1
c03_monday bell,.1,1
c03_sniffle phonebuzz,.7,.2
c03_big_sneeze sneeze,.15,.8 wind,.45,.9
c03_tiny_sneeze sneeze,.35,.4
c03_ice_grow glassbreak,.1,.4 glassbreak,.55,.5
c03_ice_stop snowsteps,0,.6 glassbreak,.5,.3
c03_flare fireburst,.35,.8
c03_ladder metalcreak,.4,.6
c03_twins_up chatter,.0,.8 metalcreak,.5,.8
c03_twins_between snowsteps,.1,1
c03_twins_drop metalcrash,.55,.9
c03_vale_gate snowsteps,.2,1.4
c03_vale_scan phonebuzz,.2,.3 phonebuzz,.6,.3
c03_vale_door snowsteps,.1,1.2
c03_needle phonebuzz,.5,.4
c03_hold heartbeat,.1,1.4
c04_arena crowdcheer,0,1.6
c04_live camera,.3,.3
c04_blaze_walks fireburst,.3,.8
c04_number_one arenacheer,.1,1.5
c04_fence snowsteps,.2,1
c04_two_metres steamhiss,.5,.4
c04_windup fireburst,.4,.9
c04_puff steamhiss,.25,.5 squelch,.45,.3
c04_dragon steamhiss,.3,.4
c04_spark pop,.3,.2 pop,.65,.2
c04_one_laughs laugh,.2,.9
c04_all_laugh laugh,0,1.6
c04_forty chime,.2,.5 buzzer,.6,.5
c04_captain paper,.4,.4
c04_dad_stops heartbeat,.2,1
c04_night wind,.1,1.4
c04_throws fireburst,.2,1.2
c04_smoking steamhiss,.2,.9
c04_bigger fireburst,.1,1.3
c04_redder fireburst,.1,1.4
c04_ben_sees snowsteps,.0,.7
c04_walks_off snowsteps,.1,2
c05_map paper,.2,.5
c05_dots pop,.15,.2 pop,.45,.2 pop,.75,.2
c05_photos camera,.2,.3 camera,.6,.3
c05_kitphoto camera,.3,.3
c05_wheels metalcreak,.3,.6
c05_desk paper,.4,.5
c05_stamp stomp,.4,.4
c05_leaves snowsteps,.1,1.5
c05_corner snowsteps,.1,.5 gasp,.55,.5
c05_heard heartbeat,.1,1.4
c05_fell heartbeat,.3,1.2
c05_walks snowsteps,.1,1.8
c05_window curtain,.0,.0
c06_hall chatter,.0,1.2
c06_stage snowsteps,.3,1
c06_stands gasp,.45,.6
c06_turn crowdgasp,.3,.9
c06_scream crowdscream,.1,1.2 snowsteps,.5,.9
c06_ceiling metalcreak,.4,.6
c06_drop bodyfall,.5,.5
c06_hazard buzzer,.25,.6
c06_band phonebuzz,.5,.4
c06_banned gatecreak,.2,1
c06_goes_in snowsteps,.1,1
c06_returns snowsteps,.1,1
c06_box thump,.6,.4
c06_sorry paper,.3,.4
c06_forgave heartbeat,.4,1
c06_closes door,.45,.7
c06_slides paper,.2,.7
c06_note paper,.2,.6
c06_heroday fireworks,.1,1.6 crowdcheer,.3,1.6
c06_fans arenacheer,.1,1.5
c06_show whoosh,.2,.9
c06_beep phonebuzz,.2,.3 phonebuzz,.6,.3
c06_tv tvstatic,.0,.4
c06_captain arenacheer,.2,1
c06_smoking steamhiss,.3,1
c07_asks applause,.1,1.5
c07_gets fireburst,.3,1
c07_cant_stop fireburst,.1,1.4
c07_spin fireburst,0,1.6
c07_run crowdscream,0,1.4 snowsteps,.4,1
c07_archive tvstatic,0,.5
c07_kmh wind,.1,1.6
c07_water whistle,.0,.0
c07_pip wind,.2,1.5
c07_heat fireburst,.0,1.8
c07_realise heartbeat,.1,1.4
c07_out door,.05,.4 snowsteps,.3,1.6
c07_climax_wide fireburst,0,1.8
c07_flood crowdscream,.1,1.3
c07_climax_ben steamhiss,.2,1
c07_eye fireburst,.1,1
c07_near_you steamhiss,.4,.5
c07_carry heartbeat,.2,1.4
c07_fall whoosh,.2,.6
c07_pick heartbeat,.1,1.4
c07_up whoosh,.1,1.5
c07_turn whoosh,.4,.8
c07_fastest whoosh,.1,1.3
c07_grab punch,.25,.4 steamhiss,.4,.6
c07_speed wind,.1,1.8
c07_ball whoosh,.2,1.4
c07_into fireburst,.2,1.2
c07_wrist catch,.4,.4
c07_collapse steamhiss,.05,2
c07_three_fall wind,.1,1.4
c07_twenty_down wind,.1,1.4
c07_cord swish,.3,.4 pop,.6,.3
c07_unfolds inflate,.0,1.7
c07_castle inflate,.0,1.6
c07_land bounce,.2,.6 bounce,.55,.6
c07_puff steamhiss,.3,.4 squelch,.45,.3
c07_silence wind,.1,1.4
c07_clapping applause,.1,1.9
c08_board chime,.3,.7
c08_flip keys,.2,.8 chime,.7,.6
c08_door snowsteps,.2,.9
c08_sign metalcreak,.4,.4
c08_train fireburst,.4,.6
c08_candle fireburst,.3,.4
c08_locker metalcreak,.3,.5 door,.7,.4
c08_june plate,.4,.5
c08_fizz steamhiss,.3,.4
c08_puts paper,.4,.5
c08_lunch whoosh,.4,.9
c08_stops swish,.3,.4
c08_purpose whoosh,.4,.5
c08_catch catch,.3,.4
c08_hug heartbeat,.2,1.2
c08_air whoosh,.2,.9
c08_down bounce,.6,.4
""")
for _n in ("c05_window", "c07_water"):      # keep the keyword rule for these
    EXACT.pop(_n)
EXACT["c07_water"] = [("steamhiss", .3, 1.6)]


class _Cues(dict):
    def get(self, action, default=None):
        if action in self:
            return dict.__getitem__(self, action)
        for key, sounds in KEYWORDS:
            if re.search(r"(^|_)" + key, (action or "").lower()):
                return list(sounds)
        return default if default is not None else []


CUES = _Cues(EXACT)
_BEDS = {**{n+":red": ("fireroar",) for n in ("stadium", "stadium_ground", "stadium_high", "stadium_landing")},
         "stadium_high:night": ("wind",), "stadium_landing:night": ("wind",), "home_street:night": ("breeze",), "stadium": ("fireroar",), "stadium:night": ("chatter",), "academy": ("schoolyard", "birds"), "courtyard": ("schoolyard", "birds"),
         "main_hall": ("chatter",), "hallway": ("chatter",), "cape_door": ("chatter",), "cape_room": ("studio",), "cafeteria": ("cafeteria",),
         "chem_lab": ("studio",), "gym": ("chatter",), "arena": ("chatter",), "arena:night": ("wind",), "home_street": ("street", "birds"),
         "home_street:dusk": ("street",), "home_dinner": ("studio",), "flashback": ("birds",), "office": ("studio",), "assembly": ("chatter",),
         "behind_gym": ("birds",), "home_hall": ("studio",), "ben_room": ("studio",), "home_living": ("studio",)}


class _Bed(dict):
    def get(self, stage, default=()):
        base = (stage or "").split("+")[0]
        name = base.split(":")[0]
        return dict.get(self, base) or dict.get(self, name) or dict.get(self, name.rsplit("_", 1)[0], default)


BED = _Bed(_BEDS)
BED_FILE = {"schoolyard": ("479539", "schoolyard"), "storm": ("554136", "storm")}
BED_LEVEL = {n: .25 for v in _BEDS.values() for n in v}
BED_LEVEL["fireroar"] = .45
GAINS = dict(fireburst=.034, steamhiss=.014, inflate=.02, arenacheer=.010, crowdgasp=.012, gasp=.016, laugh=.014, buzzer=.012, fireworks=.014, chatter=.008, camera=.018, stomp=.026, heartbeat=.03, tvstatic=.010, crowdcheer=.009, crowdscream=.012, thunder=.02, snowsteps=.012, applause=.012, storm=.02)
