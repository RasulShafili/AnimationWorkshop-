"""Motion QA config for heavyhouse (read only by motionqa_run via `fk <film> qa`). Keys: cartoon-longform SKILL "Motion QA (auto)"."""
import hh_cast as _HC

LEADS = {"BEN", "ROSIE", "OMAR", "MAYA", "MOM", "DAD", "GRANDPA", "PARK", "VOSS", "COACH"}
HERO_COL = tuple(_HC.CAST["BEN"].top)          # nobody else wears the hero's blue

PROPS = {}

# People legitimately off the floor: hops / floats outside (Ben is feather-light), the jump for the shelf,
# the sofa carried overhead with Maya on it, the flash-forward photo, kids drawn inside photos.
AIR_ACTIONS = {"shelf_jump", "land_crack", "ben_bounce", "gym_hop", "roof_land", "wave_hard", "float_fence",
               "carry_sofa", "set_down", "door_out", "spring_back"}

WAIVE = {
    # c07_n3 over-the-shoulder: Maya + Omar are big foreground figures framed from behind, cut by the frame on purpose
    # wedding photo / Grandpa photo: people drawn INSIDE a framed picture on the wall (not on a floor of the set)
    # ben_crawls_down: head-first stair crawl, toes rest on the tread ABOVE the knees (floor point = knee tread)
    "FLOATING": {"wedding_ins", "grandpa_photo", "recorder_play", "storm_memory", "ben_crawls_down"},
    "SEAT_MISSING": {"carry_sofa", "set_down"},     # Maya sits on the sofa Ben carries (sofa2 registered at its own height)
    # A2.prone bodies lie flat (lean 1.48): the arm lies along the back, so the standing-person "elbow up" rule misfires;
    # team_pinned is additionally squashed to .55 height (pancake gag)
    "ELBOW": {"omar9_flat", "omar9_nope", "team_pinned", "step_three", "maya_hates"},
    # thought-cloud Maya fades in with the cloud (c04_n2); Voss appears hidden behind the van body (nearer lane) and
    # walks out from behind it (c05_n7)
    "POP": {"ben_thinks", "voss_van", "shower_door", "maya_rec"},   # + Ben/Dad step through the door (clipped by it)              # + Rosie appears in the opening bathroom door
    # Ben and Dad rest their hands on the kitchen island top (mugs on the counter; the island hides the body below)
    "HANDS_LOW": {"talk_nightly"},
    # c06_b1: bubble stays top-left above Ben; the push-in moves his head left so the screen-clamped box centre ends
    # just left of the tail root on the last frames (same bubble, no visible flip)
    "BUBBLE_FLIP": {"ben_confess"},
    # arms out for balance while airborne (jump for the shelf, feather-light bounce, hop, float over the fence, wave lift-off)
    "ARM_DIR": {"shelf_jump", "ben_bounce", "gym_hop", "float_fence", "wave_hard"},
    # Maya says the line into the tread, face down on step three (to the house, not to Ben)
    "EYELINE": {"maya_hates"},
    # Rosie sits up IN the motel bed (interact.lie_in_bed sitting=True): her seat is the mattress, ~.5 m above the floor,
    # so the head top is as high as a standing child's (the floor-seat height rule does not know beds)
    "SEAT_TORSO": {"dad_leaves", "dad_lied", "ben_confess"},
    # Dad walks out of the motel room past the right frame edge ("he goes outside"): leaving the frame is the action
    "EDGE_CUT": {"dad_leaves", "maya_rec"},
}

HEIGHTS = dict(_HC.HEIGHT)
