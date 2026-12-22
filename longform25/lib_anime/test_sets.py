"""Set library test (about 20 s): marks gate, key grammar, determinism, and the shared cast (la_cast) on a seat and on the floor.
    python3 test_sets.py            -> /tmp/test_sets.jpg shows the last composite"""
import sys
import time

import numpy as np

import sets_lib as SL

t0 = time.time()
bad = SL.check()
assert not bad, bad[:10]
for g, ks in SL.GROUPS.items():
    for k in ks:
        SL.parse(k)
for n in SL.NAMES:
    assert "center" in SL.marks(n)["stand"], n
    for f in ("wide", "medium", "close"):
        x, y, w, h = SL.framings(n)[f]
        assert x >= 0 and y >= 0 and x + w <= SL.W + 1 and y + h <= SL.H + 1, (n, f)
a, b = SL.R._build("living_room:night")[0], SL.R._build("living_room:night")[0]
assert all(np.array_equal(np.asarray(p[1]), np.asarray(q[1])) for p, q in zip(a, b)), "bake is not deterministic"
del a, b
import la_acting as A
import la_moves as M

key = "living_room"
q, s = SL.seat(key, "sofa_l"), SL.stand(key, "center")
im = SL.paint(key, cast=[(q["floor"], A.layer(lambda c: M.draw(c, "sofa", "ROSIE", t=1., **A.on_seat(SL, key, "sofa_l", "ROSIE")))),
                         (s["y"], A.layer(lambda c: M.draw(c, "talk", "BEN", t=1., d=-1, **A.on_floor(SL, key, s["x"], s["y"]))))])
im.resize((1600, 900)).save("/tmp/test_sets.jpg", quality=88)
print(f"OK: {len(SL.NAMES)} sets, marks, framings, determinism, cast on seat and floor ({time.time() - t0:.0f} s)")
