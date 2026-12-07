#!/usr/bin/env python3
"""python3 show.py list | stills [names/indices] | render [from to] [force]"""
import sys, os
from core import *
from core import _job

if __name__ == "__main__":
    load_shots(); cmd = sys.argv[1]
    if cmd == "list":
        for k, (st, fn, nm) in enumerate(SHOTS): print(f"{k:3d} {st:7.2f} {nm}")
    elif cmd == "stills":                                  # one still per shot (middle) → out/stills/NNN_name.jpg
        os.makedirs(f"{O}/stills", exist_ok=True); want = sys.argv[2:]
        for k, (st, fn, nm) in enumerate(SHOTS):
            if want and nm not in want and str(k) not in want: continue
            en = SHOTS[k + 1][0] if k + 1 < len(SHOTS) else G["total"]
            for q, tag_ in ((.15, "a"), (.85, "b")):
                to_pil(render_frame(st + (en - st) * q)).convert("RGB").resize((960, 540)).save(f"{O}/stills/{k:03d}{tag_}_{nm}.jpg", quality=85)
    elif cmd == "render":
        n = int(G["total"] * FPS); a = int(float(sys.argv[2]) * FPS) if len(sys.argv) > 2 and sys.argv[2] != "force" else 0
        b = int(float(sys.argv[3]) * FPS) if len(sys.argv) > 3 and sys.argv[3] != "force" else n
        SP = int(os.environ.get("SP", "6")); step = 30
        with Pool(SP) as pool:
            done = 0
            for r in pool.imap_unordered(_job, [(x, min(x + step, b)) for x in range(a, b, step)]):
                done += r
                if done % 900 < step: print(f"{done}/{b - a}", flush=True)
