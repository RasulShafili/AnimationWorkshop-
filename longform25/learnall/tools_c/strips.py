"""6-frame motion strips per shot for review (5 shots per sheet, ≤1600 px wide, label = shot id + line text).
    python3 longform25/learnall/tools_c/strips.py c02 c03            # chapters or shot-id prefixes → out/strips/
    --live    render frames now (core.render_frame) instead of reading out/frames (dev loop, no render needed)
Frames: first+3 %, 4 inner, last−3 % of each shot."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "pipeline"))
from PIL import Image, ImageDraw, ImageFont

from filmkit import film as FM


def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"):
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def main(args):
    live = "--live" in args
    keys = [a for a in args if not a.startswith("--")]
    FM.load(str(HERE))
    from filmkit import core
    reg = core.registry()
    shots = [s for s in reg.shots if any(s.id.startswith(k) for k in keys)]
    out = HERE / "out" / "strips"
    out.mkdir(parents=True, exist_ok=True)
    tw, th, n = 400, 225, 4
    lab = 34
    f1, f2 = font(15), font(12)
    frames_dir = HERE / "out" / "frames"
    sheets = []
    for si in range(0, len(shots), 4):
        group = shots[si:si + 4]
        sheet = Image.new("RGB", (tw * n, (th + lab) * len(group)), "#1d1d22")
        d = ImageDraw.Draw(sheet)
        for row, s in enumerate(group):
            span = s.stop - s.start
            picks = [s.start + round(span * q) for q in (.04, .36, .68)] + [s.stop - 1 - round(span * .04)]
            y = row * (th + lab)
            d.text((6, y + 2), f"{s.id}  [{s.action}]  {span / 30:.1f}s  {s.line['who'] or 'N'}", fill="#ffd257", font=f1)
            d.text((6, y + 19), s.line["text"][:190], fill="#e8e8ee", font=f2)
            for j, fr in enumerate(picks):
                path = frames_dir / f"{fr:05d}.jpg"
                im = core.render_frame(fr) if live or not path.exists() else Image.open(path)
                sheet.paste(im.convert("RGB").resize((tw - 2, th)), (j * tw, y + lab))
                d.text((j * tw + 4, y + lab + 2), f"{fr}", fill="#ffffff", font=f2)
        name = out / f"strip_{group[0].id}_{group[-1].id}.jpg"
        sheet.save(name, quality=86)
        sheets.append(name)
        print(name, flush=True)
    return sheets


if __name__ == "__main__":
    main(sys.argv[1:])
