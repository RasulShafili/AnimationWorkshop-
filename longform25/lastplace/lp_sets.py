"""All places of Last Place. import lp_sets registers them; use them through lp_world (LP.Scene, LP.bake, LP.at ...).
CLI: python3 lp_sets.py look <key> [more keys]   -> /tmp/lps/<key>.jpg (plate, 1600 px)
     python3 lp_sets.py check                     -> library numeric gate on the lp_* marks"""
import sys
from pathlib import Path

import lp_world as LP
import sets_lib as SL

import lp_sets_track
import lp_sets_arena
import lp_sets_gate
import lp_places


def names():
    return sorted(k for k in SL.R.FLOORS if k.startswith("lp_"))


if __name__ == "__main__":
    if sys.argv[1] == "look":
        Path("/tmp/lps").mkdir(exist_ok=True)
        for k in sys.argv[2:]:
            im = LP.picture(k, .3, box=(0, 0, 2400, 1350))
            im.save("/tmp/lps/%s.jpg" % k.replace(":", "_").replace("+", "_"), quality=88)
    elif sys.argv[1] == "check":
        bad = SL.check(names())
        print("\n".join(bad) or "check OK", len(names()), "mark sets")
        sys.exit(1 if bad else 0)
