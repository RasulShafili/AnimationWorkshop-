"""Motion QA config for the rzK move harness."""
import rz_cast as _K
import rz_moves as _M

_N = [_K.QA_NAME.get(k, k) if isinstance(_K.QA_NAME, dict) else _K.QA_NAME(k) for k in _K.CAST if k in _K.HEIGHT]
LEADS = set(_N)
HERO_COL = tuple(_K.ch_for("BEN").top)
HEIGHTS = {(_K.QA_NAME.get(k, k) if isinstance(_K.QA_NAME, dict) else _K.QA_NAME(k)): _K.HEIGHT[k] for k in _K.CAST if k in _K.HEIGHT}
PROPS = {}
SEATS = {
    "is_moves.sofa_prop": lambda a: [(a["x"] - a["w"] * a["H"] / 2, a["x"] + a["w"] * a["H"] / 2, a["floor"] - a["seat"] * a["H"])]
    if a["layer"] == "back" else [],
    "rz_moves.bench": lambda a: [(a["x"] - a["w"] * a["H"] / 2, a["x"] + a["w"] * a["H"] / 2, a["floor"] - a["h"] * a["H"])],
}
AIR_ACTIONS = {n for n, m in _M.MOVES.items() if m.air} | {"fall_land", "pair_swoop_grab", "pair_wrist_catch", "pair_castle_fall", "pair_finale", "pair_little_hug"}
# little Ben IS the hero (aged 7), so he wears the hero blue on purpose
WAIVE = {
    # flying level, the trailing arm lies along her side: "the other way" is simply toward her feet
    "ARM_DIR": {"cruise", "loop"},
    "LOOKALIKE": {f"{n}_LBEN_{x}" for n in _M.MOVES for x in "RL"} | {"pair_little_hug", "pair_write_sorry"},
}
ELBOW_BACKWARD = True
HEAD_EDGE = True

