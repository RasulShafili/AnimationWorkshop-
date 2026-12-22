"""Run Motion QA on a film built on the hdcore pattern (render_frame(frame, shot, qa_preview=True) + registry()).

    python3 longform25/ifn/motionqa_run.py longform25/hidden                 # whole film, every 2nd frame
    python3 longform25/ifn/motionqa_run.py longform25/hidden --shots c03_n7 c05 --stride 1
Writes <film>/out/motionqa.json and <film>/out/motionqa.txt (sorted by severity) and prints the text summary.
Exit code 1 when there are hits.
Optional film config <film>/motionqa_cfg.py: LEADS, HERO_COL, PROPS, SEATS, STATIC_SEATS, AIR_ACTIONS, ALLOW_FACE,
WAIVE, THRESH (see motionqa.py / cartoon-longform SKILL "Motion QA (auto)").
"""
import argparse
import importlib
import json
import os
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
try:
    from filmkit import jobs                      # started through fk
    from filmkit.checks import CUT_CODES
except ImportError:
    sys.path.append(str(HERE.parent / "pipeline"))
    from filmkit import jobs
    from filmkit.checks import CUT_CODES
G = {}


def _setup(film, core_name):
    os.chdir(film)
    for p in (str(film), str(HERE)):
        if p not in sys.path:
            sys.path.insert(0, p)
    core = importlib.import_module(core_name)
    shots = core.registry().shots
    core.render_frame(shots[0].start, shots[0], qa_preview=True)       # import the lazy shot modules
    cfg = importlib.import_module("motionqa_cfg") if (film / "motionqa_cfg.py").exists() else None
    import motionqa as M
    M.install(cfg)
    G.update(core=core, shots=shots, cfg=cfg, M=M)


def _work(job):
    index, frames = job
    core, M, shot = G["core"], G["M"], G["shots"][index]
    out = []
    for f in frames:
        M.begin(f, shot)
        try:
            core.render_frame(f, shot, qa_preview=True)
        except Exception as e:                       # a crash is a finding too
            M.end()
            out.append(dict(frame=f, shot=shot.id, stage=shot.stage, error=repr(e)[:200]))
            continue
        out.append(M.end())
    return out


def _fmt(h):
    return (f"S{h['sev']} {h['shot']:<12} f{h['frames'][0]}-{h['frames'][1]} {h['check']:<14} {h['who']:<18} "
            f"x{h['n']:<3} {h['detail']}")


def main(argv=None):
    """Returns (ids of the checked shots, set of ids with hits or render errors)."""
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("film")
    ap.add_argument("--core", default="hdcore")
    ap.add_argument("--stride", type=int, default=2)
    ap.add_argument("--workers", type=int, default=None, help="default: from free RAM and cores")
    ap.add_argument("--shots", nargs="*", help="shot-id prefixes (default: all)")
    ap.add_argument("--out", default=None, help="output stem (default <film>/out/motionqa)")
    ap.add_argument("--top", type=int, default=60, help="summary lines to print")
    ap.add_argument("--dump", help="also pickle the raw records here (retune thresholds later with --load)")
    ap.add_argument("--load", help="skip rendering: analyse records from a --dump pickle")
    a = ap.parse_args(argv)
    film = Path(a.film).resolve()
    t0 = time.time()
    _setup(film, a.core)
    shots = G["shots"]
    ids = {s.id for s in shots}
    names = set(a.shots or ())
    sel = [i for i, s in enumerate(shots) if not a.shots or s.id in names or any(
        s.id.startswith(p) for p in a.shots if p not in ids)]
    shards = []
    for i in sel:
        s = shots[i]
        fr = list(range(s.start, s.stop, a.stride))
        shards += [(i, fr[j:j + 60]) for j in range(0, len(fr), 60)]
    chosen = set(sel)
    for i in sel:                                 # the frames on the other side of each cut, for the continuity checks
        for j, f in ((i - 1, shots[i - 1].stop - 3), (i + 1, shots[i + 1].start + 2 if i + 1 < len(shots) else 0)):
            if 0 <= j < len(shots) and j not in chosen:
                shards.append((j, [f]))
    records, errors = [], []
    if a.load:
        import pickle
        records, errors = pickle.load(open(a.load, "rb"))
        keep = {shots[i].id for i in sel}
        records = [r for r in records if r["shot"] in keep]
    else:
        for (i, fr), recs, err in jobs.run(_work, shards, a.workers):
            for r in recs or [dict(frame=fr[0], shot=shots[i].id, stage=shots[i].stage, error=err[-200:])]:
                (errors if "error" in r else records).append(r)
    if a.dump:
        import pickle
        pickle.dump((records, errors), open(a.dump, "wb"))
    hits = G["M"].analyse(records, shots, G["cfg"], stride=a.stride)
    names = {shots[i].id for i in sel}
    hits = [h for h in hits if h["shot"] in names or h["check"] in CUT_CODES]
    stem = Path(a.out) if a.out else film / "out" / "motionqa"
    stem.parent.mkdir(parents=True, exist_ok=True)
    counts = Counter(h["check"] for h in hits)
    meta = dict(film=str(film), stride=a.stride, shots=len(sel), frames=len(records), seconds=round(time.time() - t0),
                counts=dict(counts), render_errors=errors[:20])
    Path(str(stem) + ".json").write_text(json.dumps(dict(meta=meta, hits=hits), indent=1))
    lines = [f"motion QA {film.name}: {len(sel)} shots, {len(records)} frames (stride {a.stride}), "
             f"{len(hits)} hits {dict(counts)}, {meta['seconds']} s"]
    if errors:
        lines.append(f"RENDER ERRORS: {len(errors)} frames, first: {errors[0]['shot']} f{errors[0]['frame']} "
                     f"{errors[0]['error']}")
    lines += [_fmt(h) for h in hits]
    Path(str(stem) + ".txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:a.top + 2]))
    if len(lines) > a.top + 2:
        print(f"... {len(lines) - a.top - 2} more in {stem}.txt")
    return [shots[i].id for i in sel], {h["shot"] for h in hits} | {e["shot"] for e in errors}


if __name__ == "__main__":
    sys.exit(1 if main()[1] else 0)
