"""D1 QA: one frame per second (out/frames = the frames of out/final.mp4), 640 px tiles, 4x3 sheets → out/d1/.
Label = m:ss + shot id + action.  python3 tools_c/d1sheets.py [--step 30] [--from SEC] [--to SEC]"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "pipeline"))
from PIL import Image, ImageDraw, ImageFont

from filmkit import film as FM

F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)


def main(a):
    step = int(a[a.index("--step") + 1]) if "--step" in a else 30
    t0 = float(a[a.index("--from") + 1]) if "--from" in a else 0
    t1 = float(a[a.index("--to") + 1]) if "--to" in a else 1e9
    FM.load(str(HERE))
    from filmkit import core
    shots = core.registry().shots
    fdir = HERE / "out" / "frames"
    n = len(list(fdir.glob("*.jpg")))
    picks = [f for f in range(0, n, step) if t0 * 30 <= f <= t1 * 30]
    out = HERE / "out" / "d1"
    out.mkdir(parents=True, exist_ok=True)
    tw, th, lab = 640, 360, 24
    for si in range(0, len(picks), 12):
        grp = picks[si:si + 12]
        sh = Image.new("RGB", (tw * 4, (th + lab) * 3), "#1d1d22")
        d = ImageDraw.Draw(sh)
        for j, fr in enumerate(grp):
            s = next((s for s in shots if s.start <= fr < s.stop), None)
            x, y = (j % 4) * tw, (j // 4) * (th + lab)
            sec = fr / 30
            d.text((x + 4, y + 3), f"{int(sec // 60)}:{sec % 60:04.1f} f{fr} {s.id if s else '-'} {s.action if s else ''}"[:62],
                   fill="#ffd257", font=F)
            sh.paste(Image.open(fdir / f"{fr:05d}.jpg").convert("RGB").resize((tw, th)), (x, y + lab))
        name = out / f"d1_{si // 12:02d}_{grp[0] // 30:03d}s.jpg"
        sh.save(name, quality=84)
        print(name, flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
