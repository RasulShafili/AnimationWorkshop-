"""Review sheets for visual QA: one row per shot, n frames from first to last, its id, frame numbers and the spoken line.

    fk <film> sheet [--shots c03 ...] [-n 4]      → out/sheets/<first shot>.jpg, at most 1600 px wide, 6 shots per page
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

from . import core, render
from . import film as _film

WIDTH, ROWS = 1600, 6


def _font(size):
    for name in ("DejaVuSans.ttf", "LiberationSans-Regular.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def spoken(shot, fps):
    """The words said while this shot is on screen ('…' marks a line that began before or goes on after it)."""
    words = shot.line["words"]
    said = [i for i, (a, b, _) in enumerate(words) if shot.start / fps <= (a + b) / 2 < shot.stop / fps]
    if not said:
        return "(no words)"
    return ("… " if said[0] else "") + " ".join(words[i][2] for i in said) + (" …" if said[-1] < len(words) - 1 else "")


def main(only=(), n=4, dest=None):
    f = _film.current()
    shots = core.registry().shots
    idx = render.pick(only) if only else range(len(shots))
    dest = dest or f.out / "sheets"
    dest.mkdir(parents=True, exist_ok=True)
    w = WIDTH // n
    h, bar = round(w * 9 / 16), 46
    font, pages = _font(15), []
    for a in range(0, len(idx), ROWS):
        part = [shots[i] for i in idx[a:a + ROWS]]
        page = Image.new("RGB", (WIDTH, len(part) * (h + bar)), "#17181d")
        d = ImageDraw.Draw(page)
        for row, s in enumerate(part):
            y = row * (h + bar)
            frames = render.sample_frames(s, n)
            for col, i in enumerate(frames):
                p = f.frames / f"{i:05d}.jpg"
                if render.frame_ok(p):
                    with Image.open(p) as im:
                        im.draft("RGB", (w, h))
                        page.paste(im.convert("RGB").resize((w - 4, h - 4), Image.Resampling.BILINEAR), (col * w + 2, y + 2))
                else:
                    d.text((col * w + 12, y + 12), f"frame {i} missing", fill="#ff7a7a", font=font)
            who = s.line["who"] or "NARRATOR"
            text = textwrap.wrap(f"{s.id}  [{' '.join(map(str, frames))}]  {who}: {spoken(s, f.fps)}", WIDTH // 8)[:2]
            d.text((8, y + h + 3), "\n".join(text), fill="white", font=font, spacing=3)
        out = dest / f"{part[0].id}.jpg"
        page.save(out, quality=86)
        pages.append(out)
    print(f"{len(pages)} sheets in {dest}: " + " ".join(p.name for p in pages))
    return pages
