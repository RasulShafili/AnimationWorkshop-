"""Encode out/frames/%05d.jpg + out/audio.wav → out/final.mp4 (x264 crf 18, AAC 192k). Refuses missing frames."""
import subprocess
from os import getpid

from . import core
from . import film as _film


def main():
    f = _film.current()
    frames = core.registry().shots[-1].stop
    for i in range(frames):
        path = f.frames / f"{i:05d}.jpg"
        if not path.is_file() or path.stat().st_size < 5000:
            raise SystemExit(f"Missing or incomplete frame {i} — run render first")
    partial = f.out / f"final.{getpid()}.partial.mp4"
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-threads", "2", "-framerate", str(f.fps),
        "-i", str(f.frames / "%05d.jpg"), "-i", str(f.out / "audio.wav"),
        "-filter_threads", "2", "-vf", "format=yuv420p", "-t", f"{frames / f.fps:.9f}",
        "-c:v", "libx264", "-threads", "4", "-preset", "veryfast", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(partial),
    ], check=True)
    partial.replace(f.out / "final.mp4")
    print(f.out / "final.mp4")
