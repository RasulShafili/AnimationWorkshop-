"""Motion QA gate: runs longform25/ifn/motionqa_run.py on the loaded film through filmkit.core.

`--changed` checks the shots of the last render (out/changed.txt), `--pending` every shot drawn since it last passed
(out/qa_pending.txt). Writes out/motionqa.json/.txt. Shots without hits at --stride 1 leave the pending list. Exit code 1 when there
are hits or frames that crash (`--no-fail`: always 0).
The film's QA config is the module named in [modules] qa_cfg (default motionqa_cfg.py, optional).
"""
import sys

from . import film as _film
from . import render


def main(extra):
    f = _film.current()
    extra = list(extra)
    soft = "--no-fail" in extra
    for flag, name in (("--changed", "changed.txt"), ("--pending", "qa_pending.txt")):
        if flag in extra:
            path = f.out / name
            ids = [ln.split()[0] for ln in path.read_text().splitlines() if ln.strip()] if path.exists() else []
            if not ids:
                print(f"qa: out/{name} is empty — nothing to check")
                return
            extra += ["--shots", *ids]
    extra = [a for a in extra if a not in ("--changed", "--pending", "--no-fail")]
    if f.mod.get("qa_cfg", "motionqa_cfg") != "motionqa_cfg":
        sys.modules["motionqa_cfg"] = f.module("qa_cfg")
    import motionqa_run as MR                     # longform25/ifn is on sys.path (film.load)
    if "--out" not in extra and f.out != f.dir / "out":
        extra += ["--out", str(f.out / "motionqa")]
    checked, bad = MR.main([str(f.dir), "--core", "filmkit.core", *extra])
    stride = extra[extra.index("--stride") + 1] if "--stride" in extra else "2"
    if stride == "1" and (f.out / "qa_pending.txt").exists():          # only the check of every frame counts as done
        render.pending(done=[i for i in checked if i not in bad])
    if bad and not soft:
        raise SystemExit(f"qa: {len(bad)} shots with hits: {' '.join(sorted(bad)[:30])}")
