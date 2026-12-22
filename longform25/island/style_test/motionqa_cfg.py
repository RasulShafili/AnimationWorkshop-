"""Motion QA config for the isStyle demo (read by longform25/ifn/motionqa_run.py --core is_demo)."""
import is_cast as _K

LEADS = {"BEN"}
HERO_COL = tuple(_K.ch_for("BEN", True).top)
HEIGHTS = {"BEN": _K.HEIGHT["BEN"]}
PROPS = {}
AIR_ACTIONS = set()
WAIVE = {}
ELBOW_BACKWARD = True   # owner 2026-12-18: impossible elbows on any character, any frame
HEAD_EDGE = True
