"""Render the locked real timeline to a numbered 1080p JPEG sequence."""
import argparse
import json
from multiprocessing import get_context

from PIL import Image, ImageDraw

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from timeline import FPS, OUT
from lcore_l import render_frame, registry

EXPORT = OUT

FRAMES = EXPORT / "frames"


def batch(bounds):
    start, stop = bounds
    for i in range(start, stop):
        path = FRAMES / f"{i:05d}.jpg"
        if path.exists() and path.stat().st_size > 5000:
            continue
        temp = path.with_suffix(".tmp")
        render_frame(i).save(temp, format="JPEG", quality=90, subsampling=0)
        temp.replace(path)
    return stop-start


def overview():
    width, height = 640, 360
    frames = list(range(0, registry().shots[-1].stop, FPS*10))
    sheet = Image.new("RGB", (4*width, ((len(frames)+3)//4)*(height+22)), "#212129")
    labels = ImageDraw.Draw(sheet)
    for index, frame in enumerate(frames):
        x, y = index%4*width, index//4*(height+22)
        path = FRAMES / f"{frame:05d}.jpg"
        with Image.open(path) as image:
            sheet.paste(image.resize((width, height), Image.Resampling.LANCZOS), (x, y))
        secs = frame // FPS
        labels.text((x+4, y+height+4), f"{secs//60:02}:{secs%60:02}  {registry().at(frame).id}",
                    fill="white")
    sheet.save(OUT / "overview_real.jpg", quality=93)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, choices=range(1, 5), default=4)
    args = parser.parse_args()
    film = registry()
    assert json.loads((OUT / "global.json").read_text())["mode"] == "real"
    assert all(shot.duration >= (1.2 if shot.line["who"] and not shot.dialogue else 1.6)
               for shot in film.shots)
    FRAMES.mkdir(parents=True, exist_ok=True)
    stop = film.shots[-1].stop
    jobs = [(start, min(start+30, stop)) for start in range(0, stop, 30)]
    done = 0
    with get_context("fork").Pool(args.workers) as pool:
        for i, count in enumerate(pool.imap_unordered(batch, jobs), 1):
            done += count
            if i % 30 == 0 or i == len(jobs):
                print(f"{done}/{stop} frames", flush=True)
    overview()


if __name__ == "__main__":
    main()
