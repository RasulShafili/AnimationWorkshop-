"""Motion QA config (fk qa). Exceptions that are meant belong into the chapter file: AIR, WAIVE, NEW_TIME, with a comment why."""
import cast as _C
import shots as _S
from filmkit.lib import walk_zone

LEADS = set(_C.LEADS)
HEIGHTS = _C.HEIGHT

def WALK(stage):
    zone = walk_zone(stage)
    # lc_school.diners uses two banks of tables. Its dance rig anchors
    # sit 17 pixels above each tabletop at y=640 and y=888.
    if stage.startswith('lc_cafeteria+dance'):
        zone['floor'] = zone['floor'] + [
            [(x,y-6),(x+790,y-6),(x+790,y+20),(x,y+20)]
            for x in (0,1610) for y in (623,871)]
    return zone
ELBOW_BACKWARD = HEAD_EDGE = True
AIR_ACTIONS, WAIVE, NEW_TIME = _S.AIR, _S.WAIVE, _S.NEW_TIME
