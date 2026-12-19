"""Motion QA config (read only by motionqa_run via `fk <film> qa`). Keys: cartoon-longform SKILL "Motion QA (auto)".
Wired to la_cast in part C (laC C1): LEADS, HEIGHTS, ELBOW_BACKWARD as in ninjavalley v2+."""
import cast as _C

LEADS = set(_C.LEADS)
HERO_COL = tuple(_C.CAST["BEN"].top)          # nobody else wears the hero's blue
HEIGHTS = dict(_C.HEIGHT)
PROPS = {}
AIR_ACTIONS = set()   # filled by the shot modules (flights, falls, swims, climbs) — see shots.AIR
WAIVE = {}            # {"CHECK": {action or shot id}} — comment why
ELBOW_BACKWARD = True # owner 2026-12-18 (ninjavalley): impossible elbows on any character, any frame
HEAD_EDGE = True
try:                                          # shot modules declare their airborne actions
    import shots as _S
    AIR_ACTIONS |= set(getattr(_S, "AIR", ()))
    for _k, _v in getattr(_S, "WAIVE", {}).items():
        WAIVE.setdefault(_k, set()).update(_v)
except Exception:                             # noqa: BLE001  (QA must still load if a shot module is broken)
    pass
