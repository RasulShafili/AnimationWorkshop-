"""v3 E6 audit sheets: every 0.25 s of each bearded shot at 640 px, 2×3 per sheet → out/v3/beard/"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "pipeline"))
from PIL import Image, ImageDraw
from filmkit import film as F
F.load(str(HERE))
import filmkit.core as CORE
ids = [l.split()[0] for l in (HERE / "out/v3/bearded.txt").read_text().split("\n") if l.strip()]
if sys.argv[1:]:
    ids = [i for i in ids if any(i.startswith(p) for p in sys.argv[1:])]
sh = {s.id: s for s in CORE.registry().shots}
od = HERE / "out/v3/beard"; od.mkdir(parents=True, exist_ok=True)
for f in od.glob("*.jpg"):
    if not sys.argv[1:] or any(f.name.startswith(p) for p in sys.argv[1:]): f.unlink()
n = 0
for sid in ids:
    s = sh[sid]
    frs = list(range(s.start, s.stop, 8))
    for k in range(0, len(frs), 6):
        chunk = frs[k:k + 6]
        o = Image.new("RGB", (1280, 3 * 378), "white"); d = ImageDraw.Draw(o)
        for i, fr in enumerate(chunk):
            im = Image.open(HERE / "out/frames" / f"{fr:05d}.jpg").resize((640, 360))
            x, y = (i % 2) * 640, (i // 2) * 378
            o.paste(im, (x, y + 18)); d.text((x + 4, y + 3), f"{sid} f{fr} t={fr/30//60:.0f}:{fr/30%60:04.1f}", fill="red")
        o.save(od / f"{sid}_{k//6:02d}.jpg", quality=82); n += 1
print(n, "sheets")
