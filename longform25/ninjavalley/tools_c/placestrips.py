"""V2b: placement strips from rendered frames. Each row = one shot (stage set, not insert): 3 frames (15/50/85 %) at
640x360 + label. 5 rows per sheet (1920 wide) → out/qa_v2b/strips/<dir>/p_NN.jpg + index.txt.
python3 tools_c/placestrips.py [--frames out/frames] [--dir v1] [--shots id ...]"""
import argparse, json, os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
FILM = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(FILM.parents[0] / "pipeline"), str(FILM.parents[0] / "ifn"), str(FILM)]
os.chdir(FILM)
from filmkit import film as F
F.load(str(FILM))
import filmkit.core as core
ap = argparse.ArgumentParser(); ap.add_argument("--frames", default="out/frames"); ap.add_argument("--dir", default="v1")
ap.add_argument("--shots", nargs="*"); ap.add_argument("--all", action="store_true")
a = ap.parse_args()
ins = {k for k, v in json.loads(Path("out/qa_v2b/inserts.json").read_text()).items() if v > .6}
shots = [s for s in core.registry().shots if (a.shots and any(s.id.startswith(p) for p in a.shots))
         or (not a.shots and (a.all or s.id not in ins))]
od = Path("out/qa_v2b/strips") / a.dir; od.mkdir(parents=True, exist_ok=True)
for f in od.glob("p_*.jpg"): f.unlink()
font = ImageFont.truetype("DejaVuSans-Bold.ttf", 22)
idx = []
for n in range(0, len(shots), 5):
    grp = shots[n:n + 5]
    im = Image.new("RGB", (1920, 372 * len(grp)), "black"); d = ImageDraw.Draw(im)
    for r, s in enumerate(grp):
        for c, q in enumerate((.15, .5, .85)):
            fr = int(s.start + q * (s.stop - 1 - s.start))
            p = Path(a.frames) / f"{fr:05d}.jpg"
            if p.exists():
                im.paste(Image.open(p).convert("RGB").resize((640, 360)), (c * 640, r * 372))
        d.text((8, r * 372 + 4), f"{s.id}  {s.stage}  {s.action}", font=font, fill=(255, 255, 0), stroke_width=2, stroke_fill=(0, 0, 0))
    name = od / f"p_{n // 5:02d}.jpg"; im.save(name, quality=85)
    idx.append(f"{name.name}: " + " ".join(s.id for s in grp))
(od / "index.txt").write_text("\n".join(idx) + "\n")
print(len(shots), "shots,", len(idx), "sheets →", od)
