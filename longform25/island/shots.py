"""Line-locked picture beats for "What If You Had Infinite IQ on a Deserted Island?" (filmkit shots module, isC1 —
copied from loser/shots.py).
Beat = (stage, camera (x, y, zoom), size, action, dialogue); zoom .8 = the whole 2400×1350 plate.
Painters are keyed by ACTION in shots_c01 … shots_c08 (each has CUTS + ACT dicts; C1 owns c01–c04, C2 owns c05–c08).
Each module may add AIR (airborne actions for motion QA), WAIVE, INSERTS (full-frame, no grade/near), NO_NEAR,
`overlay(c, shot, u, t, camera)` and `move(cam, shot, u)`, and fill is_action.HITS / SLOWMO / THUMPS for its actions.
play() wraps every painter: night/dusk grade on what the painter draws (not on k.post FX), the plate's near layer over
the cast, then k.post FX (thump rings, glows) on top. Lines without beats yet render a placeholder."""
import importlib
from pathlib import Path

from filmkit.core import FPS  # noqa: F401
import is_kit as KT
from is_sets import label, box, grad as gradient

ACT = {}
MODS = []
AIR = set()
WAIVE = {}
INSERTS = set()
for _name in ("shots_c01", "shots_c02", "shots_c03", "shots_c04", "shots_c05", "shots_c06", "shots_c07", "shots_c08"):
    if not (Path(__file__).resolve().parent / (_name + ".py")).exists():
        continue                                  # not written yet (loser/ is on sys.path: never import its copy)
    _m = importlib.import_module(_name)
    if "/island/" not in str(_m.__file__):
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
    for lid in r.line_order:                      # lines without beats yet → placeholder
        if lid in authored:
            beats, cues, mins = authored[lid]
            r.cut(lid, beats, cues=cues, min_seconds=mins)
        else:
            r.cut(lid, [KT.B("beach", 1200, 675, .8, "todo_" + lid, "wide")])


def placeholder(k):
    c, sh = k.c, k.shot
    gradient(c, 0, 0, 2400, 1350, "cfd6e0", "aab5c4")
    box(c, 300, 380, 1800, 560, "f4f6f9", 30)
    label(c, f"PLACEHOLDER  {sh.id}  ·  {sh.stage}", 1200, 450, 44, "c63c3c")
    label(c, "“" + sh.line["text"][:80] + "”", 1200, 700, 32, "5a6070")


_LAST = {"stage": None}


def _free_caches(key):
    """7 GB machine: drop plate caches when the shot changes (plates are ~13 MB each, layers ~50 MB)."""
    if _LAST["stage"] == key:
        return
    _LAST["stage"] = key
    import gc
    import filmkit.core as CORE
    import is_sets as LS
    for f in (CORE.background, KT.near_surface, KT.plate_surface, KT.layer_surface, LS._bake, LS._layers):
        f.cache_clear()
    gc.collect()


def play(c, shot, u, t, rigs):
    _free_caches((shot.stage, shot.id))
    k = KT.Ctx(c, shot, u, t, rigs)
    fn = ACT.get(shot.action)
    if fn is None:
        placeholder(k)
        return
    g = None if shot.action in INSERTS else KT.begin_grade(k)
    if shot.action not in INSERTS:
        KT.near(k)
    fn(k)
    KT.end_grade(k, g)
    k.fg()
    for f in k.post:
        f()


def overlay(c, shot, u, t, camera):
    for m in MODS:
        fn = getattr(m, "overlay", None)
        if fn:
            fn(c, shot, u, t, camera)
    KT.fx_overlay(c, shot, u, camera)


def move(cam, shot, u):
    if shot.action in INSERTS:                       # full-frame inserts: cancel the core drift, slow push only
        cam = dict(cam); cam["cx"] -= 60 * shot.drift * u / cam["z"]
    for m in MODS:
        f = getattr(m, "move", None)
        if f:
            cam = f(cam, shot, u)
    return KT.fx_camera(cam, shot, u)
