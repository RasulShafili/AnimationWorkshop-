"""out/c1/p/index.txt: page | shot | action | length | words spoken during the shot (no drawing)."""
import sys, glob, re
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film
film.load(HERE)
from filmkit import core
by = {s.id: s for s in core.registry().shots}
out = []
for f in sorted(glob.glob(str(HERE / "out/c1/p/c0*.txt"))):
    for ln in open(f):
        pg, sid, act, dur = [x.strip() for x in ln.split("|")[:4]]
        s = by[sid]
        t0, t1 = s.start / 30, s.stop / 30
        ws = s.line["words"]
        said = " ".join(w[2] for w in ws if t0 - .12 <= w[0] < t1)
        out.append(f"{pg} | {sid} | {act} | {dur} | {said}")
(HERE / "out/c1/p/index.txt").write_text("\n".join(out)); print(len(out)); print("\n".join(out[:4]))
