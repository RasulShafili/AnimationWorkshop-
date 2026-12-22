"""Motion QA config (read only by motionqa_run via `fk <film> qa`). Keys: cartoon-longform SKILL "Motion QA (auto)".
Wired to is_cast (via cast.py) by isC1 (2026-12-21), copied from loser + moves_qa (isK harness): LEADS, per-build
HEIGHTS (px, by cast id AND by Ch name — Park 1.78 m, Kai 1.70 m, Rosie 1.24 m, Tank 1.62 m …), ELBOW_BACKWARD.
Shot modules add their airborne actions (AIR) and waivers (WAIVE, each with a reason) — collected by shots.py."""
import cast as _C
import is_cast as _K

LEADS = set(_C.LEADS) | {_C.QA_NAME[k] for k in _C.LEADS}
HERO_COL = tuple(_K.ch_for("BEN", True).top)  # nobody else wears the hero's blue
HEIGHTS = dict(_C.HEIGHT)
HEIGHTS.update({_C.QA_NAME[k]: v for k, v in _C.HEIGHT.items()})
PROPS = {}
SEATS = {                                     # is_moves seat props (same as the isK move harness)
    "is_moves.crate": lambda a: [(a["x"] - a["w"] * a["H"] / 2, a["x"] + a["w"] * a["H"] / 2, a["floor"] - a["h"] * a["H"])],
    "is_moves.log_seat": lambda a: [(a["x"] - a["w"] * a["H"] / 2, a["x"] + a["w"] * a["H"] / 2, a["floor"] - a["h"] * a["H"])],
    "is_moves.carved_chair": lambda a: [(a["x"] - .2 * a["H"], a["x"] + .2 * a["H"], a["floor"] - a["seat"] * a["H"])],
    "is_moves.sofa_prop": lambda a: [(a["x"] - a["w"] * a["H"] / 2, a["x"] + a["w"] * a["H"] / 2, a["floor"] - a["seat"] * a["H"])]
    if a["layer"] == "back" else [],
}
AIR_ACTIONS = set()   # filled by the shot modules (falls, jumps, zipline riders, swimmers) — see shots.AIR
WAIVE = {}            # {"CHECK": {action or shot id}} — comment why
ELBOW_BACKWARD = True # owner 2026-12-18 (ninjavalley): impossible elbows on any character, any frame
HEAD_EDGE = True
try:                                          # shot modules declare their airborne actions + waivers
    import shots as _S
    AIR_ACTIONS |= set(getattr(_S, "AIR", ()))
    for _k, _v in getattr(_S, "WAIVE", {}).items():
        WAIVE.setdefault(_k, set()).update(_v)
except Exception:                             # noqa: BLE001  (QA must still load if a shot module is broken)
    pass
