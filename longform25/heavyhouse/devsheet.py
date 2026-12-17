"""Dev sheet: python3 /tmp/hh/sheet.py out.jpg shot_id[@q1,q2..] ...  renders live frames (quarter-res tiles) into one sheet."""
import sys
sys.path.insert(0, "/home/rasul/Desktop/Animations/longform25/pipeline")
from PIL import Image, ImageDraw
from filmkit import film as FM
FM.load("/home/rasul/Desktop/Animations/longform25/heavyhouse")
from filmkit import core
reg = {s.id: s for s in core.registry().shots}
out = sys.argv[1]; specs = sys.argv[2:]
rows = []
for sp in specs:
    sid, _, qs = sp.partition("@")
    qs = [float(q) for q in qs.split(",")] if qs else [.1, .5, .9]
    s = reg[sid]
    rows.append([(sid, s.start + round((s.stop - 1 - s.start) * q)) for q in qs])
tw, th = 400, 225
cols = max(len(r) for r in rows)
sheet = Image.new("RGB", (tw * cols, th * len(rows)), "#222")
d = ImageDraw.Draw(sheet)
for i, r in enumerate(rows):
    for j, (sid, f) in enumerate(r):
        try:
            im = core.render_frame(f).convert("RGB").resize((tw, th))
        except Exception as e:
            import traceback; traceback.print_exc(); im = Image.new("RGB", (tw, th), "#600")
        sheet.paste(im, (j * tw, i * th)); d.text((j * tw + 4, i * th + 2), f"{sid} {f}", fill="yellow")
sheet.save(out, quality=82); print(out)
