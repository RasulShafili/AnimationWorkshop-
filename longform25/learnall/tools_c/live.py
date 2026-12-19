"""Render frames NOW from the current code (no keys touched) → one grid jpg (2 columns, ≤1600 px).
    python3 tools_c/live.py OUT.jpg 3750 3760 ... [--crop x0,y0,x1,y1] [--w 800]"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "pipeline"))
from PIL import Image

from filmkit import film as FM


def main(a):
    crop = tuple(int(v) for v in a[a.index("--crop") + 1].split(",")) if "--crop" in a else None
    w = int(a[a.index("--w") + 1]) if "--w" in a else 800
    skip = {a.index(o) + 1 for o in ("--crop", "--w") if o in a}
    args = [v for i, v in enumerate(a) if not v.startswith("--") and i not in skip]
    out, frs = args[0], [int(v) for v in args[1:]]
    FM.load(str(HERE))
    from filmkit import core
    ims = []
    for fr in frs:
        im = core.render_frame(fr).convert("RGB")
        if crop:
            im = im.crop(crop)
        ims.append(im.resize((w, round(w * im.height / im.width))))
    cols = 1 if len(ims) == 1 else 2
    rows = (len(ims) + cols - 1) // cols
    hh = max(i.height for i in ims)
    g = Image.new("RGB", (w * cols, hh * rows), "#222")
    for j, i in enumerate(ims):
        g.paste(i, ((j % cols) * w, (j // cols) * hh))
    g.save(out, quality=88)
    print(out)


if __name__ == "__main__":
    main(sys.argv[1:])
