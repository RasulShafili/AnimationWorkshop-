"""V2b placement audit: plot every recorded foot point (motionqa --dump pickle) on its set.
python3 tools_c/feetmap.py out/qa_v2b/rec_v1.pkl [stage ...]  → out/qa_v2b/feet_<stage>.jpg (1600 wide) + feet.txt
Dot = floor point of one character in one sampled frame (world/set coords); colour per shot, label at the shot's
first point. Only frames whose camera is a real stage set are meaningful (full-frame inserts paint their own bg)."""
import pickle
import sys
from collections import defaultdict
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sets as S  # noqa: E402

out = Path("out/qa_v2b")
recs, _ = pickle.load(open(sys.argv[1], "rb"))
want = set(sys.argv[2:])
pts = defaultdict(lambda: defaultdict(list))      # stage -> shot -> [(x, y, name, Hw)]
for r in recs:
    for ch in r["chars"]:
        if ch.get("layer"):
            continue
        x, y = ch["w_floor"]
        sx, sy = ch["floor"]
        hx, hy, R = ch["head"]
        if not (-40 < sx < 1960 and hy + R > 0 and hy - R < 1080 and sy > 0):   # off screen
            continue
        pts[r["stage"]][r["shot"]].append((x, y, ch["key"], ch["Hw"], ch["sit"], ch["air"]))
font = ImageFont.truetype("DejaVuSans-Bold.ttf", 22)
COLS = [(255, 40, 40), (40, 200, 255), (255, 220, 0), (0, 255, 120), (255, 0, 255), (255, 140, 0), (255, 255, 255),
        (120, 80, 255)]
txt = []
for stage, shots in sorted(pts.items()):
    if want and stage not in want:
        continue
    try:
        im = S.bake(stage).copy()
    except Exception as e:
        print("no set", stage, e)
        continue
    d = ImageDraw.Draw(im)
    for y in range(0, 1350, 100):
        d.line((0, y, 2400, y), fill=(0, 0, 0), width=1)
        d.text((4, y + 2), str(y), fill=(0, 0, 0), font=font)
    for x in range(0, 2400, 200):
        d.line((x, 0, x, 1350), fill=(0, 0, 0), width=1)
        d.text((x + 4, 4), str(x), fill=(0, 0, 0), font=font)
    for i, (sid, ps) in enumerate(sorted(shots.items())):
        col = COLS[i % len(COLS)]
        for x, y, n, hw, sit, air in ps:
            r = 5 if not air else 3
            d.ellipse((x - r, y - r, x + r, y + r), fill=col, outline=(0, 0, 0))
        x, y, n, hw, *_ = ps[0]
        d.text((x + 8, y - 26 - 22 * (i % 3)), sid[:9] + " " + n[:4], fill=col, font=font, stroke_width=2,
               stroke_fill=(0, 0, 0))
        ys = [p[1] for p in ps]
        names = sorted({p[2] for p in ps})
        txt.append(f"{stage:<26} {sid:<12} y {min(ys):6.0f}-{max(ys):6.0f}  x {min(p[0] for p in ps):6.0f}-"
                   f"{max(p[0] for p in ps):6.0f}  {','.join(names)}")
    im.resize((1600, 900)).save(out / f"feet_{stage.replace(':', '_').replace('+', '_')}.jpg", quality=85)
maps = sorted(out.glob("feet_*.jpg"))
for i in range(0, len(maps), 4):
    sh = Image.new("RGB", (1600, 900), "black")
    for j, m in enumerate(maps[i:i + 4]):
        sh.paste(Image.open(m).resize((798, 448)), ((j % 2) * 802, (j // 2) * 452))
    sh.save(out / f"sheet_{i // 4}.jpg", quality=88)
(out / "feet.txt").write_text("\n".join(txt) + "\n")
print("\n".join(txt[:5]), "...", len(txt))
