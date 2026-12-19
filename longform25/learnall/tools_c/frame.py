"""Render single frames of shots: python3 tools_c/frame.py c06_n10c_01:.5 c06_n11_02:.2 [--w 800] → out/strips/f_<id>_<q>.jpg"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film as FM
FM.load(str(HERE))
from filmkit import core
reg = core.registry()
w = 800
args = sys.argv[1:]
if "--w" in args:
    w = int(args[args.index("--w") + 1])
by = {s.id: s for s in reg.shots}
for a in args:
    if ":" not in a:
        continue
    sid, q = a.split(":")
    s = by[sid]
    fr = s.start + min(s.stop - s.start - 1, round((s.stop - s.start) * float(q)))
    im = core.render_frame(fr).convert("RGB")
    im = im.resize((w, round(w * im.height / im.width)))
    p = HERE / "out" / "strips" / f"f_{sid}_{q}.jpg"
    im.save(p, quality=88)
    print(p)
