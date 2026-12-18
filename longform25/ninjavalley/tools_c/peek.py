"""Quick look without the full render: N frames per shot (first..last) for shots whose id starts with any prefix,
as a contact sheet (≤1600 px wide).  python3 tools_c/peek.py c01 c02_n4 [--n 3] [--w 400] [--to /tmp/peek.jpg]
Also prints errors per shot (a painter crash does not stop the sheet)."""
import argparse
import sys
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film as F  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("prefix", nargs="+")
ap.add_argument("--n", type=int, default=3)
ap.add_argument("--w", type=int, default=400)
ap.add_argument("--to", default="/tmp/peek.jpg")
ap.add_argument("--full", action="store_true", help="also save full-size PNGs next to the sheet")
a = ap.parse_args()
F.load(str(HERE))
import filmkit.core as CORE  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

reg = CORE.registry()
shots = [s for s in reg.shots if any(s.id.startswith(p) for p in a.prefix)]
W = a.w; Hh = round(W * 9 / 16)
cols = a.n
rows = []
for s in shots:
    fr = [s.start + round((s.stop - 1 - s.start) * (i + .5) / cols) for i in range(cols)]
    row = []
    for f in fr:
        try:
            im = CORE.render_frame(f, s)
            if a.full:
                im.save(f"{a.to.rsplit('.', 1)[0]}_{s.id}_{f}.png")
            im = im.resize((W, Hh))
        except Exception:
            print("ERR", s.id, f, traceback.format_exc().strip().splitlines()[-1])
            traceback.print_exc(limit=-3)
            im = Image.new("RGB", (W, Hh), (200, 40, 40))
        row.append(im)
    rows.append((s, row))
    print(s.id, s.action, f"{s.duration:.1f}s", flush=True)
lab = 18
sheet = Image.new("RGB", (cols * W, len(rows) * (Hh + lab)), "white")
d = ImageDraw.Draw(sheet)
for j, (s, row) in enumerate(rows):
    y = j * (Hh + lab)
    d.text((4, y + 2), f"{s.id} {s.action} {s.duration:.1f}s", fill=(0, 0, 0))
    for i, im in enumerate(row):
        sheet.paste(im, (i * W, y + lab))
sheet.save(a.to, quality=85)
print("sheet", a.to, sheet.size)
