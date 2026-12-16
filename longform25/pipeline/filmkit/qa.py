"""Motion QA gate: runs longform25/ifn/motionqa_run.py on the loaded film through filmkit.core.

`--changed` checks only the shots listed in out/changed.txt (written by `render`). Writes out/motionqa.json/.txt.
The film's QA config is the module named in [modules] qa_cfg (default motionqa_cfg.py, optional).
"""
import sys

from . import film as _film


def main(extra):
    f = _film.current()
    if "--changed" in extra:
        extra = [a for a in extra if a != "--changed"]
        path = f.out / "changed.txt"
        ids = path.read_text().split()[::2] if path.exists() else []
        if not ids:
            print("qa: out/changed.txt is empty — nothing changed")
            return
        extra += ["--shots", *ids]
    if f.mod.get("qa_cfg", "motionqa_cfg") != "motionqa_cfg":
        sys.modules["motionqa_cfg"] = f.module("qa_cfg")
    import motionqa_run as MR                     # longform25/ifn is on sys.path (film.load)
    if "--out" not in extra and f.out != f.dir / "out":
        extra += ["--out", str(f.out / "motionqa")]
    sys.argv = ["motionqa_run", str(f.dir), "--core", "filmkit.core", *extra]
    MR.main()
