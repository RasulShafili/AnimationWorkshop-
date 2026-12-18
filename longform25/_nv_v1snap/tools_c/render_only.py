"""Render only a contiguous run of chapters from the start (e.g. c01 c02 c03) with filmkit's incremental renderer:
the registry is cut to those shots, so placeholder chapters are not rendered.
    python3 tools_c/render_only.py c01 c02 c03 [--force-shots c03_n7 ...]"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film as F  # noqa: E402

args = sys.argv[1:]
force = []
if "--force-shots" in args:
    i = args.index("--force-shots")
    force = args[i + 1:]
    args = args[:i]
F.load(str(HERE))
import filmkit.core as core  # noqa: E402
import filmkit.render as R  # noqa: E402

reg = core.registry()
keep = [s for s in reg.shots if any(s.id.startswith(p) for p in args)]
assert keep and keep[0].start == 0 and all(a.stop == b.start for a, b in zip(keep, keep[1:])), "chapters must be contiguous from the start"
reg.shots = keep
reg.starts = [s.start for s in keep]
R.run(only=tuple(force), no_overview=True)
