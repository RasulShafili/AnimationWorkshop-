#!/usr/bin/env python3
"""frames + audio → out/draft.mp4 (960×540) or out/aura.mp4 (1080p).  python3 assemble.py draft|final"""
import os, sys, subprocess, json
D = os.path.dirname(os.path.abspath(__file__)); O = f"{D}/out"; G = json.load(open(f"{O}/global.json")); m = sys.argv[1]; FPS = 30
n = int(G["total"] * FPS); bad = [i for i in range(n) if not os.path.exists(f"{O}/frames/{i:05d}.jpg") or os.path.getsize(f"{O}/frames/{i:05d}.jpg") < 5000]
if bad: sys.exit(f"MISSING {len(bad)}: {bad[:5]}")
out = f"{O}/draft.mp4" if m == "draft" else f"{O}/iq_alien_final.mp4"
vf = "format=yuv420p" if m != "draft" else "scale=960:540,drawtext=fontfile=/home/rasul/.local/share/fonts/MontserratXB.ttf:text='DRAFT %{pts\\:hms}':fontsize=18:fontcolor=white:x=10:y=510:box=1:boxcolor=black@0.5,format=yuv420p"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{O}/frames/%05d.jpg", "-i", f"{O}/audio.wav", "-vf", vf, "-t", f"{G['total']:.2f}",
                "-c:v", "libx264", "-crf", "23" if m == "draft" else "18", "-preset", "fast" if m == "draft" else "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
print(out, os.path.getsize(out) // 1000000, "MB")
