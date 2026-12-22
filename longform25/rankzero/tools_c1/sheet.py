"""Contact sheet of film frames: python3 tools_c1/sheet.py OUT.jpg [--w 640] [--cols 4] [--at .1,.4,.7,.95] shot_id_prefix ...
(each shot = one row of frames at the given fractions). Run from rankzero with ulimit -v 1500000."""
import argparse, sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film
film.load(HERE)
from filmkit import core
from PIL import Image, ImageDraw
a = argparse.ArgumentParser()
a.add_argument("out"); a.add_argument("ids", nargs="+"); a.add_argument("--w", type=int, default=400); a.add_argument("--cols", type=int, default=4)
a.add_argument("--at", default=".06,.35,.65,.95"); a.add_argument("--page", type=int, default=0); a.add_argument("--list", action="store_true")
a = a.parse_args()
import inspect                                     # draft frames are drawn at sheet size (same 1920x1080 geometry)
_src = inspect.getsource(core.render_frame).replace("scale = .25 if qa_preview else 1", f"scale = {min(1, a.w / 1920 * 1.25)}")
assert "qa_preview else 1" not in _src
exec(_src, core.__dict__)
R = core.registry()
shots = [s for s in R.shots if any(s.id.startswith((i + "_") if "_" in i else i) or s.action == i for i in a.ids)]
if a.list:
    for s in shots: print(s.id, s.start, s.stop, round(s.duration, 2), s.stage, s.action)
    sys.exit()
at = [float(x) for x in a.at.split(",")]
h = a.w * 9 // 16
PER = a.page or len(shots)
for pg in range(0, len(shots), PER):                # --page N: one jpg per N shots (OUT_00.jpg ...) and OUT.txt with the spoken words
    part = shots[pg:pg + PER]
    n = len(part) * len(at)
    sheet = Image.new("RGB", (a.w * a.cols, h * ((n + a.cols - 1) // a.cols)))
    d = ImageDraw.Draw(sheet)
    j = 0
    for s in part:
        for p in at:
            f = s.start + min(s.stop - s.start - 1, int((s.stop - s.start) * p))
            im = core.render_frame(f, s).resize((a.w, h), Image.LANCZOS)
            x, y = a.w * (j % a.cols), h * (j // a.cols)
            sheet.paste(im, (x, y)); d.rectangle((x, y, x + 150, y + 11), fill=(0, 0, 0)); d.text((x + 2, y), f"{s.id} {(f - s.start) / 30:.1f}s", fill=(255, 255, 0))
            j += 1
    out = a.out if not a.page else a.out.replace(".jpg", f"_{pg // PER:02}.jpg")
    sheet.save(HERE / out, quality=88)
    if a.page:
        with open(HERE / a.out.replace(".jpg", ".txt"), "a" if pg else "w") as fh:
            for s in part:
                t0, t1 = s.start / 30, s.stop / 30
                ws = [w for w in s.line.get("words", []) if t0 - .1 <= (w["t0"] if isinstance(w, dict) else w[1]) < t1]
                said = " ".join((w.get("w") or w.get("word") or "") if isinstance(w, dict) else str(w[0]) for w in ws)
                fh.write(f"{Path(out).name} | {s.id} | {s.action} | {s.duration:.1f}s | said: {said or s.line['text']}\n")
print("ok", len(shots), "shots")
