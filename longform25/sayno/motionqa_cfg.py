"""Motion QA config (fk qa). Exceptions that are meant belong into the chapter file: AIR, WAIVE, NEW_TIME, with a comment why."""
import cast as _C
import shots as _S
from filmkit.lib import walk_zone

LEADS = set(_C.LEADS)
HEIGHTS = _C.HEIGHT


def WALK(stage):                        # FEET_OFF_FLOOR / ON_PROP. In the harbour people stand on the wall, in the boat and in the water: no floor polygon
    return None if stage.startswith(("sn_harbour", "sn_page")) else walk_zone(stage)


EFFECTS = {"la_fx." + n: {} for n in ("fire_ground", "fire_tornado", "wind_tornado")}                    # no straight-cut feet
ELBOW_BACKWARD = HEAD_EDGE = True
AIR_ACTIONS, WAIVE, NEW_TIME = _S.AIR, _S.WAIVE, _S.NEW_TIME


def CROWDS(stage):                      # painted crowds must move
    return [n for n in ("crowd", "people") if "with" + n in stage]
