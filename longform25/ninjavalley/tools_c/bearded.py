"""list shots where bearded Ben (pose beard > 0) is drawn: 3 sample frames per shot → out/v3/bearded.txt"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "pipeline")); sys.path.insert(0, str(HERE))
from filmkit import film as F
F.load(str(HERE))
import filmkit.core as CORE
import ben_body as BB
hit = set()
orig = BB.draw_ben
cur = [None]
def spy(c, x, y, Hs, p, *a, **kw):
    if p.get("beard", 0) > 0 and not kw.get("view") == "back":
        hit.add(cur[0])
    return orig(c, x, y, Hs, p, *a, **kw)
BB.draw_ben = spy
out = []
for s in CORE.registry().shots:
    cur[0] = s.id
    for f in (.2, .5, .8):
        try:
            CORE.render_frame(s.start + int(f * (s.stop - s.start - 1)))
        except Exception as e:
            print(s.id, "ERR", e)
    if s.id in hit:
        out.append(f"{s.id} {s.action} {s.start/30:.1f}-{s.stop/30:.1f}")
(HERE / "out" / "v3").mkdir(exist_ok=True)
(HERE / "out" / "v3" / "bearded.txt").write_text("\n".join(out) + "\n")
print(len(out))
