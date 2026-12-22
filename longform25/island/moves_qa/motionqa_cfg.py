"""Motion QA config for the isK move harness (read by longform25/ifn/motionqa_run.py --core isk_qa)."""
import is_cast as _K
import is_moves as _M

LEADS = set(_K.ORDER)
HERO_COL = tuple(_K.ch_for("BEN", True).top)
HEIGHTS = {k: _K.HEIGHT[k] for k in _K.ORDER}
PROPS = {}
SEATS = {
    "is_moves.crate": lambda a: [(a["x"] - a["w"] * a["H"] / 2, a["x"] + a["w"] * a["H"] / 2, a["floor"] - a["h"] * a["H"])],
    "is_moves.log_seat": lambda a: [(a["x"] - a["w"] * a["H"] / 2, a["x"] + a["w"] * a["H"] / 2, a["floor"] - a["h"] * a["H"])],
    "is_moves.carved_chair": lambda a: [(a["x"] - .2 * a["H"], a["x"] + .2 * a["H"], a["floor"] - a["seat"] * a["H"])],
    "is_moves.sofa_prop": lambda a: [(a["x"] - a["w"] * a["H"] / 2, a["x"] + a["w"] * a["H"] / 2, a["floor"] - a["seat"] * a["H"])]
    if a["layer"] == "back" else [],
}
AIR_ACTIONS = {"pedal", "zipline", "climb"}      # feet on pedals / hanging / on ladder rungs (not the floor point)
WAIVE = {}
ELBOW_BACKWARD = True
HEAD_EDGE = True
