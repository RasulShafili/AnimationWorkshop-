"""rzC2: render ONLY the given shots (id prefixes or action names) with filmkit's own frame writer and shot keys.
`fk render --shots` also renders every other shot of the film that has no frames yet (it only FORCES the listed ones),
so it cannot be used while the other half is still being built.   [--probe] = 3 small frames per shot, no files."""
import argparse, json, sys, time, traceback
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film, core, render
film.load(HERE)
a = argparse.ArgumentParser(); a.add_argument("ids", nargs="+"); a.add_argument("--probe", action="store_true"); a = a.parse_args()
f = film.current(); f.frames.mkdir(parents=True, exist_ok=True)
shots = [(i, s) for i, s in enumerate(core.registry().shots) if any(s.id.startswith(p + "_" if "_" in p and p.count("_") == 1 else p) or s.action == p for p in a.ids)]
t0, bad = time.time(), 0
src = render.source_hash()
for i, s in shots:
    try:
        if a.probe:
            for n in render.sample_frames(s, 7): core.render_frame(n, s, qa_preview=True)
            continue
        for n in range(s.start, s.stop): render.write_frame(n, f.frames / f"{n:05d}.jpg", s)
        key = render.preview_key(i)[1]
        p = f.out / "shotkeys.json"
        d = json.loads(p.read_text()) if p.exists() else {"_src": src, "shots": {}}
        d["shots"][s.id] = dict(fields=render.shot_fields(s), src=src, key=key)
        render._save(p, d)
        print(s.id, s.stop - s.start, round(time.time() - t0), flush=True)
    except Exception:
        bad += 1; print("FAIL", s.id, s.action, n if a.probe else "", traceback.format_exc().splitlines()[-1], traceback.format_exc().splitlines()[-4:-1], flush=True)
print("done", len(shots), "shots", bad, "failed", round(time.time() - t0), "s")
