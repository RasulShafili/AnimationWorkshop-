"""Motion QA config (fk qa). Exceptions that are meant belong into the chapter file: AIR, WAIVE, NEW_TIME, with a comment why."""
import sets as _sets  # register live geometry before walk_zone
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
