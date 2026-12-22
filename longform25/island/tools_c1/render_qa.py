"""isC1 (copied from loser) serial render + motion QA in ONE loop (no pool, 7 GB machine):
python3 tools_c1/render_qa.py <name> <shot-id prefix ...> [--skip-existing]
Each frame: motionqa.begin → core.render_frame (full 1920) → motionqa.end → out/frames/<n>.jpg (same JPEG settings as
`fk render`). Writes out/c1/<name>.txt (hits) and out/c1/<name>.log (progress)."""
import sys, time, gc
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film as FM          # noqa: E402

FM.load(str(HERE))
from filmkit import core                # noqa: E402
import motionqa_cfg as cfg              # noqa: E402
import motionqa as M                    # noqa: E402

sys.path.insert(0, str(HERE.parent / "ifn"))
import motionqa_run as MR               # noqa: E402


def main(argv):
    skip = "--skip-existing" in argv
    argv = [a for a in argv if a != "--skip-existing"]
    name, prefixes = argv[0], argv[1:]
    q = FM.current().cfg["render"]["quality"]
    frames = HERE / "out" / "frames"
    frames.mkdir(parents=True, exist_ok=True)
    out = HERE / "out" / "c1"
    log = open(out / f"{name}.log", "w")
    shots = core.registry().shots
    core.render_frame(shots[0].start, shots[0], qa_preview=True)
    M.install(cfg)
    sel = [s for s in shots if any(s.id.startswith(p) for p in prefixes)]
    records, errors = [], []
    t0 = time.time()
    for i, s in enumerate(sel):
        for f in range(s.start, s.stop):
            dst = frames / f"{f}.jpg"
            if skip and dst.exists():
                continue
            M.begin(f, s)
            try:
                im = core.render_frame(f, s)
            except Exception as e:
                M.end()
                errors.append((s.id, f, repr(e)[:200]))
                continue
            records.append(M.end())
            tmp = frames / f"{f}.tmp"
            im.save(tmp, format="JPEG", quality=q, subsampling=0)
            tmp.rename(dst)
            del im
        gc.collect()
        print(f"{i + 1}/{len(sel)} {s.id} {time.time() - t0:.0f}s", file=log, flush=True)
    hits = M.analyse(records, shots, cfg, stride=1)
    lines = [f"{len(sel)} shots, {len(records)} frames, {len(hits)} hits, {len(errors)} errors, {time.time() - t0:.0f}s"]
    lines += [f"ERR {e}" for e in errors[:20]]
    lines += [MR._fmt(h) for h in hits]
    (out / f"{name}.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:60]), file=log, flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
