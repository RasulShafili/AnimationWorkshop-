"""Film cast module for filmkit = la_cast (part B rig: forms, ELBOW_FIX, lids, overlays) + film-only extras.
PATEL (fruit stand, no lines): older man, brown cardigan, grey curly hair. BUSKID passengers are extras (greys/browns).
    rig = draw(c, who, x, floor, pose, t=0., scale=1., view="front", ch=None)"""
import ifnlib as I
import la_cast as _L
from la_cast import (CAST, HEIGHT, PPM, M, SPEAKS_AS, POWERS, FORMS, draw, height, extra)  # noqa: F401

CAST["PATEL"] = I.Ch("PATEL", "8a6a4a", pants="3a3540", shoes="3a2a20", hair="curly", hair_col="d8d4ce", head="3a2a24")
HEIGHT["PATEL"] = M(1.70)
LEADS = set(_L.LEADS) - {"KIM", "LILY", "HOST"} | {"KYLE"}
