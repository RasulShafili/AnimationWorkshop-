"""Assemble the 1080p real-timeline render with the mastered WAV."""
import subprocess
from os import getpid

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from timeline import FPS, OUT as EXPORT
from lcore_l import registry
from render_l import FRAMES


def main():
    frames = registry().shots[-1].stop
    for i in range(frames):
        path = FRAMES / f"{i:05d}.jpg"
        if not path.is_file() or path.stat().st_size < 5000:
            raise RuntimeError(f"Missing or incomplete frame {i}")
    partial = EXPORT / f"final.{getpid()}.partial.mp4"
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-threads", "2", "-framerate", str(FPS),
        "-i", str(FRAMES / "%05d.jpg"), "-i", str(EXPORT / "audio.wav"),
        "-filter_threads", "2", "-vf", "format=yuv420p", "-t", f"{frames / FPS:.9f}",
        "-c:v", "libx264", "-threads", "4", "-preset", "veryfast", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(partial),
    ], check=True)
    partial.replace(EXPORT / "final.mp4")


if __name__ == "__main__":
    main()
