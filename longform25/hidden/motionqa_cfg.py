"""Motion QA config for the hidden film (read by longform25/ifn/motionqa_run.py; never imported by the render)."""
import hd_cast as _HC

LEADS = set(_HC.HEIGHT) - {"EXTRA"}
HERO_COL = tuple(_HC.CAST["BEN"].top)          # nobody else wears the hero's blue

# Free prop draw calls: box = ink box of the call. wear=True: worn on the body (no FACE_COVER / held test).
PROPS = {
    "shots_hd.jar": {}, "shots_hd.bag": {}, "shots_hd.drum": {}, "shots_hd.camera_prop": {},
    "shots_hd.flyer": {}, "shots_hd.front_page": {}, "shots_hd.paperclip": {},
    "shots_hd.badge": {"wear": True}, "shots_hd.headphones": {"wear": True},
    "shots_nm.phone": {},
}

# Shots where people legitimately leave the floor (rope hang, jump arc): no FLOATING / SLIDE_NO_STEPS.
AIR_ACTIONS = {"rope_slide", "rope_fail", "rope_climb", "ben_dangle", "class_laughs", "jump_air"}

WAIVE = {
    "SEAT_MISSING": {"pod_tyler", "pod_open"},     # the pod seat is painted inside titan(), not a registered asset
    "LOOKALIKE": {"hoodies", "raincoat"},          # story beat: the whole school wears blue hoodies to hide Ben
}

HEIGHTS = dict(_HC.HEIGHT)                     # nominal standing heights → DEPTH_SCALE
