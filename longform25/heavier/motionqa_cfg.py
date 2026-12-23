"""Motion QA config (fk qa). Exceptions that are meant belong into the chapter file: AIR, WAIVE, NEW_TIME, with a comment why."""
import cast as _C
import shots as _S
from filmkit.lib import walk_zone

LEADS = set(_C.LEADS)
HEIGHTS = _C.HEIGHT

def WALK(stage):
    return None if stage.startswith("hv_gorge_") else walk_zone(stage)
ELBOW_BACKWARD = HEAD_EDGE = True
AIR_ACTIONS, WAIVE, NEW_TIME = _S.AIR, _S.WAIVE, _S.NEW_TIME
