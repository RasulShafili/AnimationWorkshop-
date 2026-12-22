"""isC1 (copied from loser) strip tool: python3 strip.py <out.png> <shot-id-or-prefix>... [--f .15,.5,.9] [--w 520] [--full DIR]
Renders a few frames of each matching shot (filmkit.core.render_frame) into one sheet (rows = shots), labels them.
--full DIR also saves every frame at full 1920 size (for crops). Serial, one process (7 GB machine)."""
import sys, gc
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE.parents[0] / "pipeline"))
from filmkit import film as F
F.load(str(HERE))
from filmkit import core
from PIL import Image, ImageDraw

args = sys.argv[1:]
out = args.pop(0)
fr = [.15, .5, .88]; w = 520; full = None
if "--f" in args:
    i = args.index("--f"); fr = [float(x) for x in args[i + 1].split(",")]; del args[i:i + 2]
if "--w" in args:
    i = args.index("--w"); w = int(args[i + 1]); del args[i:i + 2]
if "--full" in args:
    i = args.index("--full"); full = Path(args[i + 1]); full.mkdir(parents=True, exist_ok=True); del args[i:i + 2]
reg = core.registry()
shots = [s for s in reg.shots if any(s.id == a or s.id.startswith(a) for a in args)]
h = round(w * 9 / 16)
sheet = Image.new("RGB", (w * len(fr), (h + 22) * len(shots)), (30, 30, 36))
d = ImageDraw.Draw(sheet)
for r, s in enumerate(shots):
    for j, f in enumerate(fr):
        frame = min(s.stop - 1, s.start + round((s.stop - s.start) * f))
        try:
            im = core.render_frame(frame, s)
        except Exception as e:
            import traceback; traceback.print_exc()
            im = Image.new("RGB", (1920, 1080), (120, 0, 0))
        if full:
            im.save(full / f"{s.id}_{j}.png")
        sheet.paste(im.resize((w, h)), (j * w, r * (h + 22) + 22))
        del im; gc.collect()
    d.text((4, r * (h + 22) + 4), f"{s.id}  {s.action}  {s.duration:.2f}s  {s.stage}", fill=(255, 255, 120))
sheet.save(out)
print("shots", len(shots), "->", out)
