"""Line-locked picture beats for "What If You Trained 1,000 Years to Become the Dragon Warrior?" (filmkit shots module).
Beat = (stage, camera (x, y, zoom), size, action, dialogue). Painters are keyed by ACTION in shots_c01 … shots_c08.
Action names follow audio_cfg.CUES where a sound belongs to the action. An action without a painter falls back to a
labelled placeholder (none may remain in a finished film)."""
import importlib

import cairo

from filmkit.core import FPS  # noqa: F401
import nv_kit as KT
from sets_kit import label, box, gradient

LANG = {}
ACT = {}
MODS = []
for _name in ("shots_c01", "shots_c02", "shots_c03", "shots_c04", "shots_c05", "shots_c06", "shots_c07", "shots_c08"):
    try:
        _m = importlib.import_module(_name)
    except ModuleNotFoundError as e:
        if e.name != _name:
            raise
        continue
    MODS.append(_m)
    ACT.update(_m.ACT)
DESC = {}


def beat(stage, x, y, z, act, size="full", dlg=False, desc=""):
    if desc:
        DESC[act] = desc
    return stage, (x, y, z), size, act, dlg


def register(r):
    authored = {}
    for m in MODS:
        for lid, beats, cues, *ms in m.CUTS:
            authored[lid] = (beats, cues, ms[0] if ms else 1.2)
    for lid in r.line_order:                      # in line order; lines without beats yet → placeholder
        if lid in authored:
            beats, cues, mins = authored[lid]
            r.cut(lid, beats, cues=cues, min_seconds=mins)
        else:
            r.cut(lid, [beat("kitchen", 1200, 675, 1.0, "todo_" + lid, "wide")])


def placeholder(k):
    c, sh = k.c, k.shot
    gradient(c, 0, 0, 2400, 1350, "cfd6e0", "aab5c4")
    box(c, 300, 380, 1800, 560, "f4f6f9", 30)
    label(c, f"PLACEHOLDER  {sh.id}  ·  {sh.stage}", 1200, 450, 44, "c63c3c")
    label(c, "“" + sh.line["text"][:80] + "”", 1200, 700, 32, "5a6070")


def play(c, shot, u, t, rigs):
    k = KT.Ctx(c, shot, u, t, rigs)
    fn = ACT.get(shot.action)
    if fn is None:
        placeholder(k)
        return
    fn(k)
    k.fg()


def overlay(c, shot, u, t, camera):
    for m in MODS:
        fn = getattr(m, "overlay", None)
        if fn:
            fn(c, shot, u, t, camera)
    KT.fx_overlay(c, shot, u, camera)                 # v2 C3: impact flash + speed lines (nv_action.HITS)


NO_DRIFT = {"mom_sleep", "hana_rule", "lie_shrug"}                  # people near a frame edge (QA EDGE_CUT)


def move(cam, shot, u):
    if shot.action in NO_DRIFT:
        cam = dict(cam); cam["cx"] -= 60 * shot.drift * u / cam["z"]
    if shot.camera == (1200, 675, 1.0) and shot.size == "close":     # full-frame inserts: cancel the core drift
        cam = dict(cam); cam["cx"] -= 60 * shot.drift * u / cam["z"]
    for m in MODS:
        cam = m.move(cam, shot, u)
    return KT.fx_camera(cam, shot, u)                 # v2 C3: hit shake + push-in
