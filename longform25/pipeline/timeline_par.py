"""`timeline real` in parallel shards, same result as one run. tools/whisper-venv/bin/python longform25/pipeline/timeline_par.py longform25/<film> [shards=3]
Every shard runs filmkit's own timeline.build on a part of the lines (own out folder); the parts are then joined with the running time shifted."""
import json, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from filmkit import film as F, timeline as T


def shard(folder, i, n, out):
    f = F.load(folder, out); T.bind(f); full = T.lines(f); k = -(-len(full) // n)
    T.lines = lambda film, rel=None: full[i * k:(i + 1) * k]
    T.build(f, "real")


if __name__ == "__main__":
    if sys.argv[2:3] == ["--shard"]:
        shard(sys.argv[1], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]); sys.exit()
    folder, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 3
    f = F.load(folder); lead = float(f.cfg["timeline"]["lead_in"])
    with tempfile.TemporaryDirectory() as tmp:
        outs = [Path(tmp) / str(i) for i in range(n)]
        ps = [subprocess.Popen([sys.executable, __file__, folder, "--shard", str(i), str(n), str(o)]) for i, o in enumerate(outs)]
        if any([p.wait() for p in ps]): sys.exit("a shard failed, nothing written")
        lines, words, env, check, t = [], [], {}, "", 0.0
        for o in outs:
            g = json.loads((o / "global.json").read_text())
            for l in g["lines"]:
                l["t0"] += t; l["t1"] += t; l["words"] = [[a + t, b + t, w] for a, b, w in l["words"]]
                lines.append(l); words += l["words"]
            t += g["total"] - lead; env.update(json.loads((o / "env.json").read_text())); check += (o / "vo_check.txt").read_text()
    total = t + lead; f.out.mkdir(parents=True, exist_ok=True)
    assert [l["id"] for l in lines] == [l[1] for l in T.lines(f)], "lines lost"
    for name, d in (("global", dict(mode="real", total=total, lines=lines)), ("words", words), ("env", env)):
        (f.out / f"{name}.json").write_text(json.dumps(d, indent=1))
    (f.out / "vo_check.txt").write_text(check)
    print(f"real: {len(lines)} lines, {len(words)} words, {total:.2f}s = {int(total // 60)}:{total % 60:04.1f}")
