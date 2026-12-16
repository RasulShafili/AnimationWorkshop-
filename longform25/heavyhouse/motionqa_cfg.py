"""Motion QA config (read only by motionqa_run via `fk <film> qa`). Keys: cartoon-longform SKILL "Motion QA (auto)"."""
import cast as _C

LEADS = set(_C.HEIGHT)
HERO_COL = tuple(_C.CAST["HERO"].top)
PROPS = {}           # {"shots.phone": {}, "shots.badge": {"wear": True}}
AIR_ACTIONS = set()  # actions where people legitimately leave the floor
WAIVE = {}           # {"CHECK": {action or shot id}}  — comment why
