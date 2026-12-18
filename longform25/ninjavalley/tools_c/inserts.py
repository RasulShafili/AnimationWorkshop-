"""V2b: which shots show their stage set (feet can be checked against the set's WALK zones) and which paint their own
full-frame picture (inserts: TV, phone, close-up backdrops). Renders the middle frame of every shot at QA size with and
without shots.play and compares them. → out/qa_v2b/inserts.json {shot_id: share of pixels changed (0..1)}.
Run from the film dir: python3 tools_c/inserts.py"""
import json
import os
import sys
from pathlib import Path

import numpy as np

FILM = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(FILM.parents[0] / "pipeline"), str(FILM.parents[0] / "ifn"), str(FILM)]
os.chdir(FILM)
from filmkit import film as F  # noqa: E402

F.load(str(FILM))
import filmkit.core as core  # noqa: E402

shots = core.registry().shots
_, _, SH = core.modules()
real_play = SH.play
out = {}
for s in shots:
    f = (s.start + s.stop) // 2
    a = np.asarray(core.render_frame(f, s, qa_preview=True)).astype(np.int16)
    SH.play = lambda *a_, **k_: None
    try:
        b = np.asarray(core.render_frame(f, s, qa_preview=True)).astype(np.int16)
    finally:
        SH.play = real_play
    out[s.id] = round(float((np.abs(a - b).max(axis=2) > 40).mean()), 3)
Path("out/qa_v2b/inserts.json").write_text(json.dumps(out, indent=0))
print(sum(v > .6 for v in out.values()), "inserts of", len(out))
