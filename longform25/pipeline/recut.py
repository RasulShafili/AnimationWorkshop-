#!/usr/bin/env python3
"""Re-cut a FINISHED film without new voices: python3 longform25/pipeline/recut.py <film_dir> [--preview]
Reads <film>/recut.json, works from out/frames and out/audio_premaster.wav, writes out/recut/final.mp4 (out/final.mp4 is kept).
recut.json: {"blocks": [[a, b], ...], "picture": [[source_a, source_b, instead_of], ...]}
  blocks   source frames kept, in the new order (end not included; -1 = end of the film). Sound and picture follow them.
  picture  optional: show frames source_a..source_b in place of the frames that start at instead_of (sound unchanged).
Cut in voice gaps only; every join is checked against words.json and cross-faded over .1 s before the cut.
--preview: only the frames list, checks and the first 70 s (fast)."""
import json, os, subprocess, sys
from pathlib import Path
import numpy as np
from concurrent.futures import ThreadPoolExecutor
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from filmkit import audio, core, film, master
D = Path(sys.argv[1]).resolve(); PREVIEW = "--preview" in sys.argv
film.load(D); F = film.current(); FPS = F.fps; reg = core.registry()
total = reg.shots[-1].stop
cfg = json.loads((D/"recut.json").read_text())
blocks = [(a, total if b < 0 else b) for a, b in cfg["blocks"]]
out = F.out/"recut"; fr = out/"frames"; fr.mkdir(parents=True, exist_ok=True)

words = [(a, b, w, k) for k, l in reg.lines.items() for a, b, w in l["words"]]
for a, b in blocks:                                             # no cut inside a word (the cross-fade ends AT the cut, so a word may start right there)
    for t, side in ((a/FPS, "in"), (b/FPS, "out")):
        for x, y, w, k in words:
            if x < t < y+.02 and t < total/FPS-.1: raise SystemExit(f"cut {side} at {t:.2f} s is inside {k} '{w}' {x:.2f}-{y:.2f}")
order = [i for a, b in blocks for i in range(a, b)]
swap = {t+k: s+k for s, e, t in cfg.get("picture", []) for k in range(e-s)}
kept = [[w for x, y, w, k in words if a/FPS <= x < b/FPS] for a, b in blocks]
new = [(x-a/FPS+sum(q-p for p, q in blocks[:n])/FPS, w) for n, (a, b) in enumerate(blocks) for x, y, w, k in words if a/FPS <= x < b/FPS]
(out/"words.txt").write_text("\n".join(f"{t:.2f} {w}" for t, w in new))
print(f"{total} -> {len(order)} frames, {total/FPS:.1f} -> {len(order)/FPS:.1f} s; first word at {new[0][0]:.2f} s; joins:")
for n in range(1, len(blocks)): print("  …"+" ".join(kept[n-1][-4:]), "|", " ".join(kept[n][:5])+"…")
for p in fr.glob("*.jpg"): p.unlink()
for n, i in enumerate(order): os.link(F.frames/f"{swap.get(i, i):05d}.jpg", fr/f"{n:05d}.jpg")   # hard links: no disk space

sr = audio.SR
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(F.out/"audio_premaster.wav"), "-f", "f32le", "-ac", "2", "-ar", str(sr), "-"], check=True, capture_output=True).stdout, "<f4").reshape(-1, 2); fade = round(.1*sr)
y = np.zeros((round(len(order)/FPS*sr), x.shape[1]), "float32"); at = 0
for n, (a, b) in enumerate(blocks):
    i, j = round(a/FPS*sr), min(len(x), round(b/FPS*sr)); lead = min(fade, i) if n else 0
    s = x[i-lead:j].copy(); r = np.linspace(0, np.pi/2, fade)[:, None]
    if n: s[:lead] *= np.sin(r[-lead:])
    else: s[:round(.01*sr)] *= np.linspace(0, 1, round(.01*sr))[:, None]
    if n < len(blocks)-1: s[-fade:] *= np.cos(r)
    p = round(at/FPS*sr)-lead; s = s[:len(y)-p]; y[p:p+len(s)] += s; at += b-a
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(sr), "-i", "-", "-c:a", "pcm_f32le", str(out/"premaster.wav")], input=y.tobytes(), check=True)
audio.loudnorm(out/"premaster.wav", out/"audio.wav")

LIMIT = "alimiter=limit=0.76:level=disabled:attack=2:release=60"      # AAC adds up to 1 dB to single peaks
N = min(len(order), 70*FPS) if PREVIEW else len(order); piece = 900
def enc(a):
    p = out/f"seg_{a:06d}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-threads", "2", "-framerate", str(FPS), "-start_number", str(a), "-i", str(fr/"%05d.jpg"),
        "-frames:v", str(min(piece, N-a)), "-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-threads", "3", "-video_track_timescale", "15360", str(p)], check=True)
    return p
with ThreadPoolExecutor(4) as ex: segs = list(ex.map(enc, range(0, N, piece)))
(out/"list.txt").write_text("".join(f"file '{p.name}'\n" for p in segs))
name = out/("preview.mp4" if PREVIEW else "final.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "concat", "-i", str(out/"list.txt"), "-i", str(out/"audio.wav"), "-map", "0:v", "-map", "1:a",
    "-c:v", "copy", "-af", LIMIT, "-c:a", "aac", "-b:a", "192k", "-t", f"{N/FPS:.6f}", "-movflags", "+faststart", str(name)], check=True)
for p in segs: p.unlink()
for c in master.check(name, N, FPS, F.cfg["audio"]["loudness"], None, out/"sheet.jpg"): print("PASS" if c.ok else "FAIL", c.name, c.detail)
print(name)
