"""v3 review strips: one row per shot, N evenly spaced frames from out/frames (or --live render), label = id + film time.
python3 tools_c/v3strip.py c01_n0_02 c06_n7_01 --n 6 --w 260 --to /tmp/s.jpg [--live] [--crop x0,y0,x1,y1 (0..1)]
Rows are split into several sheets when the sheet would exceed --maxh px."""
import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "pipeline"))
from PIL import Image, ImageDraw  # noqa: E402
from filmkit import film as F  # noqa: E402

F.load(str(HERE))
import filmkit.core as CORE  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("ids", nargs="+")
ap.add_argument("--n", type=int, default=6)
ap.add_argument("--w", type=int, default=260)
ap.add_argument("--to", default="/tmp/v3s.jpg")
ap.add_argument("--live", action="store_true")
ap.add_argument("--crop", default="")
ap.add_argument("--maxh", type=int, default=1600)
ap.add_argument("--range", default="0,1", help="fraction range of the shot, e.g. .3,.7")
a = ap.parse_args()
reg = CORE.registry()
sh = {s.id: s for s in reg.shots}
ids = [s.id for s in reg.shots if any(s.id.startswith(p) for p in a.ids)]
crop = [float(v) for v in a.crop.split(",")] if a.crop else None
r0, r1 = [float(v) for v in a.range.split(",")]
w = a.w
h = int(w * (9 / 16 if not crop else (crop[3] - crop[1]) * 1080 / ((crop[2] - crop[0]) * 1920)))
rows = []
for sid in ids:
    s = sh[sid]
    row = Image.new("RGB", (w * a.n, h + 16), "white")
    d = ImageDraw.Draw(row)
    for j in range(a.n):
        f = r0 + (r1 - r0) * (j + .5) / a.n
        fr = s.start + min(int(f * (s.stop - s.start)), s.stop - s.start - 1)
        if a.live:
            im = CORE.render_frame(fr)
            im = im if isinstance(im, Image.Image) else Image.fromarray(im)
        else:
            im = Image.open(HERE / "out" / "frames" / f"{fr:05d}.jpg")
        im = im.convert("RGB")
        if crop:
            W_, H_ = im.size
            im = im.crop((int(crop[0] * W_), int(crop[1] * H_), int(crop[2] * W_), int(crop[3] * H_)))
        row.paste(im.resize((w, h)), (j * w, 16))
        d.text((j * w + 3, 2), f"{fr / 30 // 60:.0f}:{fr / 30 % 60:04.1f}", fill="red")
    d.text((3, 2), sid + "  " * 6, fill="blue")
    rows.append(row)
sheets, cur = [], []
for r in rows:
    if cur and (len(cur) + 1) * r.height > a.maxh:
        sheets.append(cur); cur = []
    cur.append(r)
if cur:
    sheets.append(cur)
for k, rs in enumerate(sheets):
    out = Image.new("RGB", (w * a.n, sum(r.height for r in rs)), "white")
    y = 0
    for r in rs:
        out.paste(r, (0, y)); y += r.height
    p = a.to if len(sheets) == 1 else a.to.replace(".jpg", f"_{k}.jpg")
    out.save(p, quality=85)
    print(p, out.size)
