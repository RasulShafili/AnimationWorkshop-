"""Motion QA config (read only by motionqa_run via `fk <film> qa`). Keys: cartoon-longform SKILL "Motion QA (auto)"."""
import cast as _C

LEADS = {"BEN", "ROSIE", "OMAR", "MAYA", "MOM", "LEO", "HANA", "JUN"}
HERO_COL = tuple(_C.CAST["BEN"].top)          # nobody else wears the hero's blue
PROPS = {}
# people legitimately off the floor (jumps, falls, wall run, lantern run, ...)
AIR_ACTIONS = {"steps_fail", "falls_in_pond", "falls_in_pond_x3", "bamboo_jump", "bamboo_forest_jump", "water_run",
               "wall_run", "lantern_run", "catch_person"}
WAIVE = {
    # the boulder passes the face for 2 frames while it is swung up overhead (real lift path, reads fine)
    "FACE_COVER": {"boulder_lift", "catch_person"},   # catch_person: faller's arm at the catch (1 f)
    # memory_blur: Mom/Rosie are a faded memory picture (no floor), bamboo_grow: 1-frame jump-turn switch
    "ELBOW": {"bamboo_grow", "catch_person", "block_and_fall", "cereal_drop", "jun_strike", "jun_block"},   # cereal_drop: chopstick arm behind the beard   # Leo mid-fall, 1 f (helper B)
    # lie_easy: Maya walks away seen from the BACK (hands at her sides read as "together in front")
    "HANDS_LOW": {"lie_easy", "omar_walks_home", "cake_left"},
    # over-the-shoulder shots: the near person is cut by the frame edge on purpose
    "EDGE_CUT": {"shed_tv", "hana_one_way", "hana_brother", "hana_waited"},
    # sliding on the ice in the pull (story): Rosie across the square, the grandpa past Ben
    "SLIDE_NO_STEPS": {"rosie_grabs_post", "grandpa_pull"},
    # time-lapse / montage cuts on the same set (years pass between the shots)
    # baked studio/festival crowd: its heads are recorded on one frame mid-shot → CROWD POP; frames checked, crowd steady
    "POP": {"bows", "festival_wide", "hana_whisper"},
    # sash_tie: bubble pinned left (film.toml) and clamped at the frame edge; QA side flips on 1 frame, image steady
    "BUBBLE_FLIP": {"sash_tie"},
    # a far baked-crowd figure (CROWD#22) vs Mom in the lit front row — different size/depth, reads apart
    "LOOKALIKE": {"festival_wide"},
    "CUT_JUMP": {"bamboo_grow", "falls_in_pond_x3", "split_minute", "hair_sweep", "hair_cut",
                 "cart_stop", "reach_post"}   # c07_n8 run montage: three moments at different spots of the square,
}
HEIGHTS = dict(_C.HEIGHT)
# v2 Jun staff moves: the strike wind-up reaches back on purpose (bat-ready), 3 f; ELBOW above = 1–3 transition f
WAIVE.setdefault("ARM_DIR", set()).update({"jun_strike"})
# v2 (owner 2026-12-18: arms fold backward): impossible elbows on any character, any frame
ELBOW_BACKWARD = True
# v2 (owner 2026-12-18: people walk on top of things): FEET_OFF_FLOOR / ON_PROP against nv_sets.WALK (placeqa.py, V2b)
import placeqa as _PQ
CHECKS = [_PQ.check]
# PANDA pass 2026-12-19: these hits were already in the V2c list (out/v2c/qa_c5a.txt, looked at, left as style) and came
# back only because the panda re-rendered the shots (Ben/Jun poses unchanged): staff_fight = full-speed staff dodges
# (Jun's arm passes his face mid-swing, wind-up reaches back), hana_ignores = Ben's talk gesture elbow ("pointing up")
WAIVE["FACE_COVER"].add("staff_fight")
WAIVE["ELBOW"].update({"staff_fight", "hana_ignores"})
WAIVE["ARM_DIR"].add("staff_fight")
# v3 E7: walking straight AWAY through the gate (back view, root moves up the screen into depth, steps counted in x)
WAIVE.setdefault("WALK_IN_PLACE", set()).update({"gate_step_through", "gate_second_night"})
WAIVE["EDGE_CUT"].add("no_locker")   # v3: Ben walks out of frame at the shot end on purpose
WAIVE["FACE_COVER"].add("the_block")   # v3: Jun mid-jump strike, his own arm passes his face 3 f (fast swing)
# v4 E8: carry_rosie now carries her in his arms (recorded); in c07_n11_02 she stands beside him = set down between the shots
WAIVE.setdefault("CUT_JUMP", set()).add("c07_n11_02")
HEAD_EDGE = True    # v5: head circle cut by a frame edge (ifn/motionqa HEAD_EDGE)
# v5: montage cuts (time skips) — c03_n5b_02 next morning's round after Ben ended shot 1 in the lake; c03_n8c_02 next (bigger) rock
WAIVE["CUT_JUMP"].update({"c03_n5b_02", "c03_n8c_02"})
