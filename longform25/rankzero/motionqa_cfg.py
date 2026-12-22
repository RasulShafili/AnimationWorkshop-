"""Motion QA config (rzC1). LEADS / HEIGHTS by cast id and by Ch name; seats of rz_moves and is_moves; AIR and WAIVE are
collected from the shot modules (each waiver has its reason there)."""
import cast as _C
import rz_cast as _K
import rz_moves as _M

LEADS = set(_C.LEADS) | {_C.QA_NAME[w] for w in _C.LEADS}
HERO_COL = tuple(_K.ch_for("BEN").top)
HEIGHTS = {**_C.HEIGHT, **{_C.QA_NAME[w]: _C.HEIGHT[w] for w in _C.ORDER}}
PROPS = {}
SEATS = {
    "is_moves.sofa_prop": lambda a: [(a["x"] - a["w"] * a["H"] / 2, a["x"] + a["w"] * a["H"] / 2, a["floor"] - a["seat"] * a["H"])]
    if a["layer"] == "back" else [],
    "rz_moves.bench": lambda a: [(a["x"] - a["w"] * a["H"] / 2, a["x"] + a["w"] * a["H"] / 2, a["floor"] - a["h"] * a["H"])],
}
AIR_ACTIONS = set()
WAIVE = {}
ELBOW_BACKWARD = True
HEAD_EDGE = True
import shots as _S                                          # noqa: E402

AIR_ACTIONS |= _S.AIR
for _k, _v in _S.WAIVE.items():
    WAIVE.setdefault(_k, set()).update(_v)
