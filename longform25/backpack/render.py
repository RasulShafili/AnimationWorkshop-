"""Render and audit each chapter of the locked real timeline, serially."""
import itertools
import subprocess
import time
from collections import Counter

from PIL import Image

import bcore
from bcore import Cast, FPS, I, OUT, Q, registry

FRAMES = OUT / "frames"


def main():
    film = registry()
    if not film.real:
        raise RuntimeError("Expected real timeline")
    FRAMES.mkdir(exist_ok=True)
    Q.watch(I, heights=Cast.HEIGHT)
    for chapter, shots in itertools.groupby(film.shots, lambda shot: shot.line["ch"]):
        shots = list(shots)
        video = OUT / f"{chapter}.mp4"
        audit = OUT / f"{chapter}_finish_qa.txt"
        if video.is_file() and video.stat().st_size:
            print(f"{chapter} cached; QA report present: {audit.is_file()}", flush=True)
            continue
        start = time.monotonic()
        counts = Counter()
        saved = 0
        fresh = 0
        with audit.open("w", buffering=1) as log:
            for shot in shots:
                small = []
                for frame in range(shot.start, shot.stop):
                    path = FRAMES / f"{frame:05d}.jpg"
                    exists = path.is_file() and path.stat().st_size
                    Q.begin(shot.id, wide=shot.size == "wide")
                    rendered = bcore.render_frame(frame, shot, qa_preview=bool(exists))
                    for code, detail in Q.end():
                        counts[code] += 1
                        print(frame, shot.id, code, detail, file=log)
                    if exists:
                        with Image.open(path) as cached:
                            small.append(cached.convert("L").resize((240, 135)))
                    else:
                        temp = path.with_suffix(".tmp")
                        rendered.save(temp, format="JPEG", quality=94, subsampling=0)
                        temp.replace(path)
                        small.append(rendered.convert("L").resize((240, 135)))
                        fresh += 1
                    saved += 1
                for second, delta in Q.static_check(small, fps=FPS):
                    counts["STATIC"] += 1
                    print(shot.start + round(second * FPS), shot.id, "STATIC", delta, file=log)
                print(f"{shot.id}: {saved} frames, {saved/(time.monotonic()-start):.2f} fps", flush=True)
            print(f"{chapter}: {saved} checked, {fresh} new, {dict(counts)}", file=log)
        temp = video.with_suffix(".partial.mp4")
        subprocess.run([
            "ffmpeg", "-v", "error", "-y", "-threads", "1", "-filter_threads", "1",
            "-framerate", str(FPS), "-start_number", str(shots[0].start),
            "-i", str(FRAMES / "%05d.jpg"), "-frames:v", str(saved),
            "-an", "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
            "-threads", "1", "-preset", "veryfast", "-crf", "18", str(temp),
        ], check=True)
        temp.replace(video)
        print(audit.read_text().splitlines()[-1], flush=True)


if __name__ == "__main__":
    main()
