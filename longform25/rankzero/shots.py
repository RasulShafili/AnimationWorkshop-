"""Line-locked picture beats of Ranked Zero (filmkit shots module, rzC1). Painters live in shots_c01 … shots_c08 (C1: c01–c04,
C2: c05–c08), each with CUTS + ACT (contract: rz_kit docstring). A chapter without a module, or a line without a cut, or an
action without a painter shows a placeholder."""
import gc
import importlib
from pathlib import Path

import rz_kit as KT

HERE = Path(__file__).resolve().parent
ACT, MODS, AIR, WAIVE, INSERTS = {}, [], set(), {}, set()
for _i in range(1, 9):
    _name = f"shots_c{_i:02}"
    if not (HERE / (_name + ".py")).exists():               # island/loser have the same names: never import their copy
        continue
    _m = importlib.import_module(_name)
    if Path(_m.__file__).resolve().parent != HERE:
        raise ImportError(f"{_name} resolved to {_m.__file__}")
    MODS.append(_m)
    ACT.update(_m.ACT)
    AIR |= set(getattr(_m, "AIR", ()))
    INSERTS |= set(getattr(_m, "INSERTS", ()))
    KT.NO_NEAR |= set(getattr(_m, "NO_NEAR", ()))
    for _k, _v in getattr(_m, "WAIVE", {}).items():
        WAIVE.setdefault(_k, set()).update(_v)


def register(r):
    authored = {}
    for m in MODS:
        for lid, beats, cues, *ms in m.CUTS:
            authored[lid] = (beats, cues, ms[0] if ms else 1.2)
    for lid in r.line_order:
        if lid in authored:
            beats, cues, mins = authored[lid]
            r.cut(lid, beats, cues=cues, min_seconds=mins)
        else:
            r.cut(lid, [KT.B("main_hall", 1200, 675, .8, "todo_" + lid, "wide")])


def placeholder(k):
    KT.rrect(k.c, 300, 380, 1800, 420, 30, "f4f6f9", "2c2558", 4)
    KT.text(k.c, f"PLACEHOLDER  {k.shot.id}  {k.a}", 1200, 480, 44, "c63c3c")
    KT.text(k.c, k.shot.line["text"][:90], 1200, 640, 34, "5a6070", maxw=1700)


_LAST = {"key": None}


def play(c, shot, u, t, rigs):
    if _LAST["key"] != (shot.stage, shot.id):               # 7 GB machine: drop the plates when the shot changes
        _LAST["key"] = (shot.stage, shot.id)
        KT.S.clear(); KT._plate.cache_clear(); KT.RS._comp.cache_clear(); KT.RS.layers.cache_clear(); KT.RC.S.clear_cache()
        from filmkit import core
        if core.background.cache_info().currsize > 2:
            core.background.cache_clear()
        gc.collect()
    k = KT.Ctx(c, shot, u, t, rigs)
    (ACT.get(shot.action) or placeholder)(k)
    KT.flush(k)
    for lst in (k.items, k.post, k.mid):                    # closures hold k, k holds them: without this every frame stays in memory
        lst.clear()
    q = rigs.get(shot.line["who"])
    _TIP["R"] = q["head"][2] if isinstance(q, dict) and q.get("head") else None


_TIP = {"R": None, "z": 1.}
_bubble0 = getattr(KT.I.bubble, "_rz0", KT.I.bubble)


def _bubble(c, text, shown, x, y, tail_to, t_in, size=34, maxw=520):
    """the core aims the tail at eye height; here it ends on the cheek edge below the eye (or on the hair when the bubble
    hangs right above the head)."""
    if _TIP["R"]:
        r = _TIP["R"] * _TIP["z"]
        sd = 1 if x >= tail_to[0] else -1
        hx, hy = tail_to[0] - sd * .84 * r, tail_to[1] - 12
        sd = 1 if x >= hx else -1
        up = _TIP.setdefault(text, abs(x - hx) < r * .9 + 110)     # decided once per line: no jump inside the shot
        tail_to = (hx + sd * .35 * r, hy - 1.12 * r) if up else (hx + sd * .92 * r, hy + .62 * r)
    return _bubble0(c, text, shown, x, y, tail_to, t_in, size, maxw)


_bubble._rz0 = _bubble0
KT.I.bubble = _bubble


def overlay(c, shot, u, t, camera):
    _TIP["z"] = camera["z"]
    for m in MODS:
        fn = getattr(m, "overlay", None)
        if fn:
            fn(c, shot, u, t, camera)
    KT.fx_overlay(c, shot, u, camera)


def move(cam, shot, u):
    if shot.action in INSERTS:
        cam = dict(cam); cam["cx"] -= 60 * shot.drift * u / cam["z"]
    cam = KT.camera_move(cam, shot, u)
    for m in MODS:
        fn = getattr(m, "move", None)
        if fn:
            cam = fn(cam, shot, u)
    return KT.fx_camera(cam, shot, u)
