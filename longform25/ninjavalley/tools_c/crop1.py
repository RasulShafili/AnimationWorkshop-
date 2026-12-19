"""render one frame live and crop around a character's head: python3 tools_c/crop1.py shot_id frac [who] [--to f]"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "pipeline")); sys.path.insert(0, str(HERE))
from filmkit import film as F
F.load(str(HERE))
import filmkit.core as CORE
from PIL import Image
ids = sys.argv[1].split(",")
fr = [float(v) for v in sys.argv[2].split(",")]
to = sys.argv[3] if len(sys.argv) > 3 else "/tmp/crop1.jpg"
sh = {s.id: s for s in CORE.registry().shots}
ims = []
for sid in ids:
    s = sh[sid]
    for f in fr:
        im = CORE.render_frame(s.start + int(f * (s.stop - s.start - 1)))
        im = (im if isinstance(im, Image.Image) else Image.fromarray(im)).convert("RGB")
        ims.append(im.resize((800, 450)))
W = 800 * min(2, len(ims)); Hh = 450 * ((len(ims) + 1) // 2)
o = Image.new("RGB", (W, Hh), "white")
for i, im in enumerate(ims):
    o.paste(im, ((i % 2) * 800, (i // 2) * 450))
o.save(to, quality=88); print(to, o.size)
