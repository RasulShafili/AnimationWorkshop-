"""cProfile of a few full-size frames: python3 tools_c1/prof.py shot_id frame_fraction"""
import cProfile, pstats, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film; film.load(HERE)
from filmkit import core
s = next(q for q in core.registry().shots if q.id == sys.argv[1]); f = s.start + int((s.stop - s.start) * .5)
core.render_frame(f, s)
t = time.time(); [core.render_frame(f + i, s) for i in range(3)]; print("s/frame", round((time.time() - t) / 3, 3))
p = cProfile.Profile(); p.enable(); core.render_frame(f + 4, s); p.disable()
pstats.Stats(p).sort_stats("tottime").print_stats(14)
