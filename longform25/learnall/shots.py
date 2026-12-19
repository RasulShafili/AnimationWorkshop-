"""Line-locked picture beats for "What If You Could Copy Any Power?" (filmkit shots module, laC 2026-12-19).
Beat = (stage, camera (x, y, zoom), size, action, dialogue); zoom .8 = the whole 2400×1350 plate.
Painters are keyed by ACTION in shots_c01 … shots_c08 (ACT dicts); each module may add AIR (airborne actions for
motion QA), WAIVE, an `overlay(c, shot, u, t, camera)` and a `move(cam, shot, u)`. play() wraps every painter:
night/storm/dusk grade on everything the painter draws (not on k.post FX), the plate's near layer over the cast,
then k.post FX (power bars, bursts) on top. INSERT actions (full-frame screens) skip the grade."""
import importlib

from filmkit.core import FPS  # noqa: F401
import la_kit as KT
from la_sets import label, box, grad as gradient

ACT = {}
MODS = []
AIR = set()
WAIVE = {}
INSERTS = set()
for _name in ("shots_c01", "shots_c02", "shots_c03", "shots_c04", "shots_c05", "shots_c06", "shots_c07", "shots_c08"):
    try:
        _m = importlib.import_module(_name)
    except ModuleNotFoundError as e:
        if e.name != _name:
            raise
        continue
    MODS.append(_m)
    ACT.update(_m.ACT)
    AIR |= set(getattr(_m, "AIR", ()))
    INSERTS |= set(getattr(_m, "INSERTS", ()))
    for _k, _v in getattr(_m, "WAIVE", {}).items():
        WAIVE.setdefault(_k, set()).update(_v)


# laC motion-QA waivers (C3, 2026-12-19) — each one looked at on the frame:
for _k, _v in {
    "HEAD_EDGE": {"roof_launch", "glide_land", "speed_wings_in", "land_bridge", "omar_juggle", "ben_watches",
                  "speed_rebuild", "glide_crowd", "roof_school_front"},  # flying/speeding INTO or OUT of frame (entries/exits)
    "POP": {"gold_arrive", "streak_out", "everybody_off", "boy_slips"},   # speed arrival/exit; Rosie steps out of the
                                                                          # bus door; the boy drops out of frame
    "SEAT_MISSING": {"pond_splash"},           # he lands sitting IN the duck pond
    "CUT_JUMP": {"glide_land", "speed_wings_in", "train_race", "train_wave", "catch_boy", "patel_oranges"},   # flight/speed travel across cuts
    "HANDS_LOW": {"omar_juggle", "trip_bowl", "ben_kite_alone", "park_stroll", "boy_slips", "omar_copy_that",
                  "speed_rebuild", "catch_boy", "wreck_wide"},            # holding the bowl / hands in the hoodie pocket / sprint arms
    "SLIDE_NO_STEPS": {"trip_bowl", "ladder_fear", "van_slide", "overload_shatter", "bus_slides"},  # skid/pushed/thrown
    "FOOT_SLIDE": {"kyle_door"},
    "FACE_COVER": {"show_off_fist"},
    "ELBOW": {"boy_slips"},                    # the small boy flails as his foot slips
           # 2-frame fist pump past the face
    "DEPTH_SCALE": {"copy_giant"},             # GIANT form: 3x a person on purpose
    "EYELINE": {"ben_busy"},                   # "I'm busy." — he turns AWAY from Mom on purpose
}.items():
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
            r.cut(lid, [KT.B("kitchen", 1200, 675, .8, "todo_" + lid, "wide")])


def placeholder(k):
    c, sh = k.c, k.shot
    gradient(c, 0, 0, 2400, 1350, "cfd6e0", "aab5c4")
    box(c, 300, 380, 1800, 560, "f4f6f9", 30)
    label(c, f"PLACEHOLDER  {sh.id}  ·  {sh.stage}", 1200, 450, 44, "c63c3c")
    label(c, "“" + sh.line["text"][:80] + "”", 1200, 700, 32, "5a6070")


_LAST = {"stage": None}


def _free_caches(stage):
    """7 GB machine: drop the plate caches when the stage changes (filmkit's background lru keeps up to 36 plates;
    the current frame's background is already painted, so clearing here is safe)."""
    if _LAST["stage"] == stage:
        return
    _LAST["stage"] = stage                           # laC: key = stage AND shot id (clear per shot; inserts bake extra plates)
    import gc
    import filmkit.core as CORE
    import la_sets as LS
    import sets as S
    for f in (CORE.background, KT.near_surface, KT.plate_surface, S.bake, LS._bake, LS._layers):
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
