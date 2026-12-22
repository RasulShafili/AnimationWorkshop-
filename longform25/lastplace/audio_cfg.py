"""Last Place. Event offsets in local seconds, converted to shot fractions below."""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / "pipeline"))
from sound_index import film_audio
from filmkit import core, film

_, _, BED_FILE, GAINS, BED_LEVEL = film_audio()
QUIET = ("room_night",)
AIR = ("bed_wind_soft",)
RACE = AIR + ("bed_crowd_out",)
HALL = ("room_hall",)
ROOM = ("room_day",)
LOCATIONS = dict(lp_track=RACE, lp_arena=HALL, lp_stand=HALL, lp_hall=ROOM,
                 lp_hill=AIR, lp_balcony=AIR, lp_square=AIR, lp_aerial=AIR,
                 lp_street=("bed_city",), lp_pool=HALL, lp_warehouse=HALL,
                 cafeteria=ROOM + ("bed_cafeteria",))
BED_LEVEL.update(room_night=.013, room_day=.24, room_hall=.29, bed_wind_soft=.34,
                 bed_crowd_out=.145, bed_cafeteria=.105, bed_city=.31)
# Some stages host both normal and split shots. Keep a continuous floor there
# and play their air as timed clips, with filmkit's 25 ms edge fades.
for name in BED_LEVEL:
    GAINS[name] = BED_LEVEL[name] * (.016 if name in ("bed_crowd_out", "bed_cafeteria") else .033)
GAINS.update(power_down=.006, power_up=.009, step_floor_one=.00195,
             cloth_move=.0027, gasp_one=.0032, hand_catch=.0036, sit_down=.004,
             ball_roll=.0045, whoosh_air=.003, net_swish=.004, crunch_eat=.004,
             hit_soft=.006, paper_page=.006, paper_rustle=.009, paper_rip=.012,
             party_popper=.019, finger_snap=.013, body_fall=.015, metal_creak=.012,
             wood_rattle=.009, slam_heavy=.016, rumble_low=.014, bed_fire=.012,
             tv_static=.006, splash_small=.012, siren_far=.009, engine_run=.008,
             crowd_cheer=.009, crowd_laugh=.010, applause_small=.009, applause_big=.012)

# Visual Clock changes inside shots. Each pair is the stopped interval.
WINDOWS = {
    "c01_run_stops_world": (1.25, None), "c01_rest_starts_world": (0, .50),
    "c02_gun_and_stop": (3.28, None), "c02_second_step": (0, 1.30),
    "diving": (.55, None), "wake": (0, .14),
    "failing": (1.28, None), "soles": (0, .52),
    "c07_roof_breaks_snap": (.62, None), "c07_roof_lands_on_empty_chairs": (0, .28),
    "c08_every_morning_one_second": (.62, 1.28),
    "c08_one_step_then_rosie": (.32, None), "c08_world_goes_on": (0, .45),
}

def stopped(stage):
    return bool({"stop", "withstop"} & set(stage.replace(":", "+").split("+")))

def location(stage):
    if stage.startswith("lp_track:dusk"):
        return AIR
    return LOCATIONS.get(stage.split(":")[0], ROOM)

SPLIT = set()

class Beds(dict):
    def get(self, stage, default=()):
        if stopped(stage) or stage in SPLIT:
            return QUIET
        return location(stage)

BED = Beds()
CUES = {}

# Spot effects only. No general keyword fallback, including for dialogue.
EVENTS = {
    "c01_carry_under_glass": "gasp_one .33 .56 cloth_move 2.4 .4",
    "c01_set_down": "cloth_move .76 .44 sit_down 1.23 .33",
    "c01_smoking_shoes": "whoosh_air .55 .38",
    "c01_somebody_moves": "cloth_move 1.06 .33",
    "c01_after_the_start": "step_floor_run .04 1.65",
    "c01_one_shoe": "gasp_one .36 .6",
    "c02_seven_finish": "step_floor_run .51 2.55 crowd_cheer 2.08 2.1",
    "c02_everybody_laughs": "crowd_laugh .03 1.8",
    "c02_gun_and_stop": "finger_snap 2.14 .19 party_popper 2.18 .45 step_floor_run 2.31 .96",
    "c02_lifts_boy": "cloth_move .45 .49",
    "c02_fixes_hat": "hand_catch .76 .2",
    "c02_second_step": "step_floor_run 1.32 .9",
    "c02_far_tape": "crowd_cheer .51 1.95",
    "c02_omar_marches": "step_floor_walk .03 2.15",
    "c02_kit_items": "paper_rustle .29 .51 tv_static 1.43 .21",
    "c02_rosie_wins": "step_floor_run .01 1.51 paper_rip 1.21 .32 crowd_cheer 1.3 1.44",
    "c02_memory_medal": "paper_page .87 .49",
    "c02_dad_leaves": "siren_far .01 2.1 step_floor_run .71 1.32",
    "c02_mom_window": "siren_far .02 1.48",
    "c02_dad_home": "keys_jingle .01 .52",
    "bows": "cloth_move .06 .36 cloth_move .9 .34 cloth_move 1.71 .34",
    "tumble_bags": "cloth_move .15 .45 body_fall .42 .69 hit_soft .63 .27 hit_soft .83 .28",
    "diving": "splash_small .34 .21",
    "awards": "paper_page .44 .55",
    "c03_lunch": "crunch_eat .79 .33",
    "leap": "whoosh_air .79 .46 sit_down 1.52 .3",
    "down": "sit_down .48 .27",
    "p4_take": "hand_catch .64 .19",
    "p4_safe": "wood_rattle .04 .44",
    "p4_last": "step_floor_walk .08 1.67",
    "p4_ride": "ball_roll .16 1.04",
    "p4_wheel": "ball_roll .05 1.1 metal_creak 1.28 .29",
    "p4_spill": "wood_rattle 0 .43 body_fall .08 .88 paper_rustle .23 .93",
    "p4_mail": "paper_page .23 .45 paper_rustle 1.12 .57",
    "p4_return": "step_floor_walk .16 2.17",
    "practice": "body_fall .55 .82", "surrender": "paper_rustle .8 .49",
    "encore": "body_fall .53 .82", "rise": "cloth_move .66 .43",
    "blocks": "step_floor_run .4 1.59", "anchor": "crowd_cheer .06 1.4",
    "pile": "body_fall .45 .77 hit_soft .71 .3 crowd_gasp .75 .77",
    "alone": "step_floor_run .01 1.81",
    "changeover": "step_floor_run .01 1.79", "call": "tv_static .58 .32",
    "railing": "metal_creak 1.31 .74 gate_metal_creak 3.09 1.51",
    "beaten": "step_floor_run .55 2.45 crowd_cheer 1.86 2.22",
    "gift": "ball_roll .01 1.54 metal_creak 1.51 .23",
    "louder": "tv_static .43 .22 tv_static 1.91 .24 tv_static 3.4 .27",
    "tabby": "cloth_move .58 .44", "spectacles": "hand_catch .75 .23",
    "mileage": "whoosh_air .35 .48",
    "alarm": "tv_static .35 .37 siren_far .72 2.63",
    "depot": "bed_fire .01 2.95 rumble_low .93 1.94 wood_rattle 1.54 .67",
    "failing": "engine_run .01 1.25 gasp_one 2.84 .58",
    "soles": "sit_down .59 .4", "stumble": "step_floor_run 1.09 .81 body_fall 2.43 .62",
    "late": "bed_fire .01 1.56", "ashes": "bed_fire .01 1.52",
    "exit_pink": "step_floor_walk .32 1.29",
    "medal_down": "paper_page 2.08 .42", "returned": "paper_page 1.22 .46",
    "give_back": "ball_roll .19 1.42", "hairline": "metal_creak .74 .41",
    "c07_city_final_crowd": "crowd_cheer .01 2.49",
    "c07_rosie_breaks_tape": "paper_rip .59 .34 crowd_cheer .66 .91",
    "c07_ben_claps_seated": "applause_small .03 2.25",
    "c07_gun_and_first_step": "finger_snap .39 .19 party_popper .43 .46 step_floor_run .53 1.02",
    "c07_crack_runs_over_glass": "metal_creak .16 .68 wood_rattle .52 .6 rumble_low .57 1.36",
    "c07_roof_breaks_snap": "rumble_low 0 .62 slam_heavy .02 .52",
    "c07_carry_under_glass_again": "gasp_one .35 .58 cloth_move 1.9 .41",
    "c07_legs_give_up": "gasp_one 1.24 .5",
    "c07_flash_warehouse_dust": "rumble_low .09 1.24",
    "c07_somebody_is_running": "cloth_move 2.36 .36",
    "c07_very_large_man": "cloth_move .49 .45",
    "c07_wipes_nose_on_shoulder": "cloth_move 1.47 .48",
    "c07_ben_sits_down": "sit_down 1.78 .41",
    "c07_relay_hands_slap": "hand_catch .72 .24",
    "c07_six_in_the_trolley": "ball_roll .08 1.65",
    "c07_omar_goes_on_top": "cloth_move .58 .44 sit_down 1.06 .38",
    "c07_takes_her_hand": "hand_catch .79 .2",
    "c07_roof_lands_on_empty_chairs": "rumble_low .29 2.21 slam_heavy .59 .66 wood_rattle .68 .81 body_fall .98 .85 wood_rattle 1.39 .7",
    "c07_two_hundred_sit_down": "body_fall .47 .62 cloth_move .62 .42",
    "c07_hot_dog_bite": "crunch_eat 1.44 .46",
    "c07_gets_up_and_walks": "step_floor_walk .94 1.68",
    "c07_crosses_the_line_last": "step_floor_walk 0 1.42 applause_small .93 .65",
    "c07_nine_thousand_stand_up": "applause_big .01 2.73 crowd_cheer .64 2.05",
    "c08_finish_camera_shutter": "camera_shutter .08 .41 camera_shutter 3.52 .42",
    "c08_blue_blur_and_medal": "paper_page .59 .52",
    "c08_dad_brings_a_chair": "step_floor_walk .04 1.6 sit_down 1.96 .42",
    "c08_dot_slaps_with_letter": "paper_page 1.5 .33 hit_soft 1.59 .23",
    "c08_bag_is_empty": "cloth_move .65 .43",
    "c08_every_morning_one_second": "paper_page .85 .31",
    "c08_radio_shouts": "tv_static .39 .28",
    "c08_one_step_then_rosie": "hand_catch 1 .23",
    "c08_walks_and_comes_last": "step_floor_walk .05 2.2 applause_small 2.48 1.62",
    "c08_omar_frames_photo": "paper_page .68 .41",
    "c08_one_runs_one_eats": "crunch_eat .51 .36",
    "c08_swap_sandwich": "hand_catch .77 .21 cloth_move .88 .29",
    "c08_world_goes_on": "wings_flap .47 1.18",
}

# Inserts, held breaths, aerial maps and the false restart in the warehouse.
NO_FEET = set("""
c01_hall_clock c01_scoreboard c01_sweat_hangs c01_eyes_slide
c02_line_out c02_line_back dots hush clue down knot p4_alibi
c07_counts_with_finger c07_hundred_and_thirty c07_he_stands_still
c07_eyes_squeezed_shut c07_shard_has_not_moved c07_memory_his_face
c07_memory_wet_eyes c07_first_rest_in_six_hours c07_omar_frozen_mid_push
c07_straight_at_him c07_two_hundred_rows_full c08_world_goes_on
""".split())
HOPS = {"sports", "street_hop", "bows", "smoky"}

def window(s):
    return WINDOWS.get(s.action, (0, None) if stopped(s.stage) else (None, None))

def build(shots):
    SPLIT.update(s.stage for s in shots if s.action in WINDOWS)
    # A handful of inserts share one action. Filmkit uses the same fractions
    # for both, so size their cue tails for the shorter cut.
    lengths = {}
    for s in shots:
        lengths[s.action] = min(s.duration, lengths.get(s.action, s.duration))

    seen = set()
    frozen = False
    for s in shots:
        key = s.action
        dur = lengths[key]
        a, b = window(s)
        cues = CUES.setdefault(key, [])

        def add(name, t, length):
            length = min(length, dur - t - .001)
            if length >= .055:
                cues.append((name, t / dur, length))

        def air(t, end):
            for name in location(s.stage):
                add(name, t, end - t)

        # The warehouse flash is a memory inside a single uninterrupted hold.
        flash = key == "c07_flash_warehouse_dust"
        if not flash:
            # hush and spares each recur without a new snap. Put their
            # transition on the outgoing cut, never on the repeated action.
            if key in ("maths", "wake"):
                add("power_down", dur - .17, .169)
            if frozen != (a == 0) and key not in ("hush", "spares"):
                add("power_down" if a == 0 else "power_up", 0, .36)
            frozen = a is not None and b is None

        if key in seen:
            continue
        seen.add(key)
        if s.stage in SPLIT and not stopped(s.stage):
            air(0, dur if a is None else a)
        if a and a > 0:
            add("power_down", a, min(.36, (b or dur)-a))
        if b:
            add("power_up", b, .36)
            air(b, dur)
        if key == "failing":
            air(3.01, 3.115)
            air(3.47, 3.55)

        parts = iter(EVENTS.get(key, "").split())
        for name, onset, tail in zip(parts, parts, parts):
            add(name, float(onset), float(tail))

        # la_moves run and jog both cycle in .56 s, sprint in .46 s.
        if key in HOPS:
            t = .51 if key != "smoky" else .27
            while t < dur:
                add("sit_down", t, .21)
                add("cloth_move", t + .13, .23)
                t += .62
        elif key in ("c07_four_feet_slow_down", "c07_legs_give_up"):
            for t in (.02, .31, .64, 1.02, 1.49):
                add("step_floor_one", t, .15)
        elif a is not None and key not in NO_FEET:
            t = {"c01_run_stops_world": .01, "failing": .01,
                 "c07_somebody_is_running": 1.12}.get(key, a + .015)
            end = {"leap": .78, "c08_both_stop": 2.35,
                   "c07_ben_sits_down": 1.44}.get(key, b or dur)
            while t < end:
                add("step_floor_one", t, min(.16, end-t))
                t += .23 if key in ("leave", "p4_scan", "c02_gun_and_stop") else .28
        cues.sort(key=lambda cue: cue[1])

try:
    film.current()
except RuntimeError:
    film.load(HERE)
build(core.registry().shots)
