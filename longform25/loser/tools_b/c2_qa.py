"""loC2 serial motion QA (no pool): python3 tools_b/c2_qa.py <name> <shot-id prefix ...> [--stride 2]
Same checks as `fk qa` (motionqa.install(motionqa_cfg), begin/render_frame(qa_preview)/end, analyse) in one process.
Writes out/c2/mq_<name>.txt and prints the hits."""
import sys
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
    stride = 2
    if "--stride" in argv:
        i = argv.index("--stride"); stride = int(argv[i + 1]); del argv[i:i + 2]
    name, prefixes = argv[0], argv[1:]
    shots = core.registry().shots
    core.render_frame(shots[0].start, shots[0], qa_preview=True)
    M.install(cfg)
    sel = [s for s in shots if any(s.id.startswith(p) for p in prefixes)]
    records, errors = [], []
    for s in sel:
        for f in range(s.start, s.stop, stride):
            M.begin(f, s)
            try:
                core.render_frame(f, s, qa_preview=True)
            except Exception as e:
                M.end()
                errors.append((s.id, f, repr(e)[:200]))
                continue
            records.append(M.end())
    hits = M.analyse(records, shots, cfg, stride=stride)
    lines = [f"{len(sel)} shots, {len(records)} frames, {len(hits)} hits, {len(errors)} errors"]
    lines += [f"ERR {e}" for e in errors[:10]]
    lines += [MR._fmt(h) for h in hits]
    (HERE / "out" / "c2").mkdir(parents=True, exist_ok=True)
    (HERE / "out" / "c2" / f"mq_{name}.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:60]))


if __name__ == "__main__":
    main(sys.argv[1:])
