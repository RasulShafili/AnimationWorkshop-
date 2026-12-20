"""loC2 serial proofs: python3 tools_b/c2_proof.py <out_name> <shot-id prefix ...> [--at .15,.5,.9] [--w 640]
Renders a few frames of every matching shot in ONE process (no pool), 640 px wide each, rows of len(at) frames,
saved as out/c2/<out_name>_<k>.jpg (≤ 4 shots per sheet, ≤ 1600 px wide when 2 frames per row).
Also: --list prints the shots with times; --frame F renders one full-size frame to out/c2/f<F>.png."""
import sys
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film as FM          # noqa: E402

FM.load(str(HERE))
from filmkit import core                # noqa: E402
from PIL import Image, ImageDraw        # noqa: E402

OUT = HERE / "out" / "c2"
OUT.mkdir(parents=True, exist_ok=True)


def main(argv):
    at, w, per = [.15, .85], 640, 4
    if "--at" in argv:
        i = argv.index("--at"); at = [float(x) for x in argv[i + 1].split(",")]; del argv[i:i + 2]
    if "--w" in argv:
        i = argv.index("--w"); w = int(argv[i + 1]); del argv[i:i + 2]
    reg = core.registry()
    fps = core.FPS
    if "--frame" in argv:
        f = int(argv[argv.index("--frame") + 1])
        core.render_frame(f).save(OUT / f"f{f}.png")
        print("wrote", OUT / f"f{f}.png", reg.at(f).id)
        return
    if argv and argv[0] == "--list":
        for s in reg.shots:
            if any(s.id.startswith(p) for p in argv[1:]):
                print(f"{s.id:14s} {s.start:6d} {s.start / fps:7.2f}s {s.duration:5.2f}s {s.stage:24s} {s.action}")
        return
    name, prefixes = argv[0], argv[1:]
    shots = [s for s in reg.shots if any(s.id.startswith(p) for p in prefixes)]
    h = round(w * 9 / 16)
    sheets = [shots[i:i + per] for i in range(0, len(shots), per)]
    for n, group in enumerate(sheets):
        im = Image.new("RGB", (w * len(at), h * len(group)), "white")
        dr = ImageDraw.Draw(im)
        for r, s in enumerate(group):
            for j, a in enumerate(at):
                f = min(s.stop - 1, s.start + int(a * (s.stop - s.start)))
                try:
                    fr = core.render_frame(f).convert("RGB").resize((w, h), Image.LANCZOS)
                    im.paste(fr, (j * w, r * h))
                except Exception:
                    traceback.print_exc(limit=-3)
                    print("ERROR in", s.id, s.action, f, flush=True)
                dr.rectangle((j * w, r * h, j * w + 330, r * h + 18), fill="black")
                dr.text((j * w + 4, r * h + 3), f"{s.id} {s.action} {a:.2f} f{f}", fill="yellow")
        p = OUT / f"{name}_{n}.jpg"
        im.save(p, quality=86)
        print("wrote", p, [s.id for s in group], flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
