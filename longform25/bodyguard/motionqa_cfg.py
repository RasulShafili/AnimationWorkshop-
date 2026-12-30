"""Motion QA config (fk qa). Exceptions that are meant belong into the chapter file: AIR, WAIVE, NEW_TIME, with a comment why."""
import cast as _C
import shots as _S
from filmkit.lib import walk_zone

LEADS = set(_C.LEADS)
HEIGHTS = _C.HEIGHT
WALK = walk_zone                        # FEET_OFF_FLOOR / ON_PROP
EFFECTS = {"la_fx." + n: {} for n in ("fire_ground", "fire_tornado", "wind_tornado")}                    # no straight-cut feet
ELBOW_BACKWARD = HEAD_EDGE = True
AIR_ACTIONS, WAIVE, NEW_TIME = _S.AIR, _S.WAIVE, _S.NEW_TIME


def CROWDS(stage):                      # painted crowds must move
    return [n for n in ("crowd", "people") if "with" + n in stage]

# Lead, 2026-12-31, all looked at in the finished frames. POP / SEAT_MISSING: the cached cafeteria crowd (KID..) is measured only in the frame where its
# picture is drawn; no lead is among them. BUBBLE / TAIL: nearest KID head behind the speaker, not a covered face. LOOKALIKE: small dark / green sweaters in the crowd.
_KIDS = {
    'BUBBLE_OVER_HEAD': ['c04_o1_01', 'c05_g1_01', 'c05_k1_01'],
    'LOOKALIKE': ['c03_n3_01', 'c05_g1_01', 'c05_k1_01', 'c05_n1_04', 'c05_n5_02', 'c05_n5_03', 'c05_n6_02', 'c05_n7_01', 'c05_n7_02', 'c05_n7_06'],
    'POP': ['c03_n3_01', 'c04_n6_02', 'c04_n6_03', 'c04_n7_02', 'c04_n7_03', 'c04_n8_01', 'c04_n8_03', 'c04_n9_01', 'c04_o1_01', 'c05_b1_01', 'c05_g1_01', 'c05_k1_01', 'c05_n1_04', 'c05_n5_02', 'c05_n5_03', 'c05_n6_02', 'c05_n7_01', 'c05_n7_02', 'c05_n7_06'],
    'SEAT_MISSING': ['c03_n3_01', 'c04_n6_02', 'c04_n6_03', 'c04_n7_02', 'c04_n7_03', 'c04_n8_01', 'c04_n8_03', 'c04_n9_01', 'c04_o1_01', 'c05_b1_01', 'c05_g1_01', 'c05_k1_01', 'c05_n1_04', 'c05_n5_02', 'c05_n5_03', 'c05_n6_02', 'c05_n7_01', 'c05_n7_02', 'c05_n7_06'],
    'TAIL_BEHIND': ['c05_n4_02'],
}
WAIVE = {k: set(v) for k, v in WAIVE.items()}
for _k, _v in _KIDS.items():
    WAIVE.setdefault(_k, set()).update(_v)
