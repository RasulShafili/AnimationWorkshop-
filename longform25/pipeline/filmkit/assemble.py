"""Encode out/frames/%05d.jpg + out/audio.wav → out/final.mp4 (x264 crf 18, AAC 192k). Refuses missing frames.

The picture is encoded in 20 s pieces side by side (two times faster than one ffmpeg with more threads) and the pieces
stay in out/segments with a stamp of their frame files: after a fix round only the touched pieces are encoded again.
"""
import hashlib
import json
import os
import subprocess

from . import core, jobs
from . import film as _film

PIECE = 600                 # frames per piece
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18"]


def _ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", *map(str, args)], check=True)


def _encode(job):
    start, count, path, stamp = job
    f = _film.current()
    part = path.with_suffix(".partial.mp4")
    _ff("-threads", 2, "-framerate", f.fps, "-start_number", start, "-i", f.frames / "%05d.jpg", "-frames:v", count,
        "-filter_threads", 1, "-vf", "format=yuv420p", *ENC, "-threads", 3, "-video_track_timescale", 15360, part)
    part.replace(path)
    path.with_suffix(".key").write_text(stamp)


def main(workers=None, out_name="final.mp4"):
    f = _film.current()
    frames = core.registry().shots[-1].stop
    seg = f.out / "segments"
    seg.mkdir(parents=True, exist_ok=True)
    pieces, todo = [], []
    for a in range(0, frames, PIECE):
        b = min(frames, a + PIECE)
        h = hashlib.sha1(json.dumps([ENC, f.fps, a, b]).encode())
        for i in range(a, b):
            p = f.frames / f"{i:05d}.jpg"
            if not p.is_file() or p.stat().st_size < 5000:
                raise SystemExit(f"Missing or incomplete frame {i} — run render first")
            h.update(f"{p.stat().st_size}.{p.stat().st_mtime_ns}".encode())
        path, key = seg / f"{a:06d}.mp4", seg / f"{a:06d}.key"
        pieces.append(path)
        if not (path.exists() and key.exists() and key.read_text() == h.hexdigest()):
            todo.append((a, b - a, path, h.hexdigest()))
    n = min(jobs.auto_workers(workers, 400), max(1, (os.cpu_count() or 4) // 3))
    print(f"assemble: {len(todo)} of {len(pieces)} pieces to encode, {n} at a time", flush=True)
    for job, _, err in jobs.run(_encode, todo, n, 400):
        if err:
            raise SystemExit(f"piece {job[0]} failed:\n{err}")
    for p in seg.glob("*.mp4"):                             # pieces past the end of a shortened film
        if p not in pieces:
            p.unlink(); p.with_suffix(".key").unlink(missing_ok=True)
    listing = seg / "list.txt"
    listing.write_text("".join(f"file '{p.name}'\n" for p in pieces))
    partial = f.out / f"{out_name}.{os.getpid()}.partial.mp4"
    _ff("-f", "concat", "-i", listing, "-i", f.out / "audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k", "-t", f"{frames / f.fps:.9f}", "-movflags", "+faststart", partial)
    partial.replace(f.out / out_name)
    print(f.out / out_name)
    return f.out / out_name
