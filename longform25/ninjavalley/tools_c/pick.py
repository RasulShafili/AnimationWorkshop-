"""Grid of chosen frames: python3 tools_c/pick.py OUT.jpg shot:q [shot:q ...] [--frames DIR] [--live]  (q 0..1)
--live renders with the current code (else reads DIR/NNNNN.jpg). 2 per row, 800x450 each, labelled."""
import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
FILM = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(FILM.parents[0] / "pipeline"), str(FILM.parents[0] / "ifn"), str(FILM)]
os.chdir(FILM)
from filmkit import film as F
F.load(str(FILM))
import filmkit.core as core
args = sys.argv[1:]; live = "--live" in args; args = [a for a in args if a != "--live"]
fd = "out/frames"
if "--frames" in args:
    i = args.index("--frames"); fd = args[i + 1]; del args[i:i + 2]
out, specs = args[0], args[1:]
sh = {s.id: s for s in core.registry().shots}
font = ImageFont.truetype("DejaVuSans-Bold.ttf", 20)
im = Image.new("RGB", (1600, 450 * ((len(specs) + 1) // 2)))
d = ImageDraw.Draw(im)
for n, sp in enumerate(specs):
    sid, q = sp.split(":"); s = sh[sid]
    f = int(s.start + float(q) * (s.stop - 1 - s.start))
    t = core.render_frame(f, s) if live else Image.open(Path(fd) / f"{f:05d}.jpg")
    x, y = (n % 2) * 800, (n // 2) * 450
    im.paste(t.convert("RGB").resize((800, 450)), (x, y))
    d.text((x + 6, y + 4), f"{sid} {q} f{f}", font=font, fill=(255, 255, 0), stroke_width=2, stroke_fill=(0, 0, 0))
im.save(out, quality=85); print("ok", out)
