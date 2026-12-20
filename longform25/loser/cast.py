"""Film cast module for filmkit = lo_cast (Codex rig: builds, elbow limits, lids, overlays) + film-only overrides.
    rig = draw(c, who, x, floor, pose, t=0., scale=1., view="front", ch=None, build=None, robe=…, head_glasses=…)
Heights are per BUILD (lo_cast.BODY[who]["height"], metres) → HEIGHT[who] px at scale 1 (251.7 px/m).
loC1 override (2026-12-20): the script's twins are "Kip, the SMALLER twin … his GIANT brother" — lo_cast had
KIP 1.44 m / KAP 1.37 m (reads swapped next to Ben 1.40). Runtime override only (lo_cast.py untouched):
KIP = kid-small 1.16 m, KAP = muscular 1.98 m."""
import lo_cast as _L
from lo_cast import (CAST, HEIGHT, BODY, BUILD, PPM, M, SPEAKS_AS, draw, height, extra)  # noqa: F401

BODY["KIP"] = dict(BODY["KIP"], height=1.16, shoulder_w=.205, hip_w=.18)
BODY["KAP"] = dict(BUILD["muscular"], height=1.98)
for _w in ("KIP", "KAP"):
    HEIGHT[_w] = M(BODY[_w]["height"])

LEADS = set(_L.LEADS) - {"REF"} - {k for k in CAST if k.startswith("EXTRA")}
