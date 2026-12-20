"""loD QA sheets from rendered frames on disk (no rendering).
python3 tools_d/sheets.py dump            -> out/d/shots.json (id, start, stop, action, stage)
python3 tools_d/sheets.py sheets [ids...] -> out/d/qa/NNN.jpg, 2 shots per sheet, 4 frames per shot (2x2 at 640 px)
Serial, image by image (7 GB machine)."""
import sys, json, gc
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "out" / "d"
OUT.mkdir(parents=True, exist_ok=True)

if sys.argv[1] == "dump":
    sys.path.insert(0, str(HERE.parents[0] / "pipeline"))
    from filmkit import film as F
    F.load(str(HERE))
    from filmkit import core
    reg = core.registry()
    rows = [dict(id=s.id, start=s.start, stop=s.stop, action=s.action, stage=s.stage) for s in reg.shots]
    (OUT / "shots.json").write_text(json.dumps(rows, indent=0))
    print(len(rows), "shots")
    sys.exit()

from PIL import Image, ImageDraw
shots = json.loads((OUT / "shots.json").read_text())
want = sys.argv[2:]
if want:
    shots = [s for s in shots if any(s["id"] == a or s["id"].startswith(a) for a in want)]
qa = OUT / ("qa_" + want[0] if want and len(want) == 1 else "qa")
qa.mkdir(exist_ok=True)
W, H, L = 640, 360, 24
FR = [.04, .35, .65, .96]
FRAMES = HERE / "out" / "frames"
for k in range(0, len(shots), 2):
    pair = shots[k:k + 2]
    sheet = Image.new("RGB", (2 * W, len(pair) * (2 * H + L)), (25, 25, 30))
    d = ImageDraw.Draw(sheet)
    for r, s in enumerate(pair):
        y0 = r * (2 * H + L)
        n = s["stop"] - s["start"]
        d.text((6, y0 + 5), f'{s["id"]}  {s["action"]}  {n / 30:.1f}s  {s["stage"]}  f{s["start"]}-{s["stop"] - 1}',
               fill=(255, 255, 120))
        for j, f in enumerate(FR):
            fn = min(s["stop"] - 1, s["start"] + round((n - 1) * f))
            p = FRAMES / f"{fn:05d}.jpg"
            if not p.exists(): raise FileNotFoundError(p)
            if p.exists():
                with Image.open(p) as im:
                    sheet.paste(im.convert("RGB").resize((W, H)), ((j % 2) * W, y0 + L + (j // 2) * H))
            d.text(((j % 2) * W + 6, y0 + L + (j // 2) * H + 4), f"f{fn}", fill=(255, 80, 80))
            gc.collect()
    sheet.save(qa / f"{k // 2:03d}.jpg", quality=88)
print(len(shots), "shots ->", qa)
