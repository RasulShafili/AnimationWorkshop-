"""Whisper check of the voices against the script + length, pitch, level. ../../tools/whisper-venv/bin/python check_vo.py [ids or prefix...]"""
import sys, re, subprocess, difflib, numpy as np
from pathlib import Path
from faster_whisper import WhisperModel
from lines import L
H = Path(__file__).resolve().parent; n = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("-", " ")).split()
sel = sys.argv[1:]; m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=2); tot = 0
for c, i, w, t in L:
    f = H / "vo16" / f"{i}.wav"
    if (sel and not any(i == s or i.startswith(s) or w == s for s in sel)) or not f.exists(): continue
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(f), "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    s, _ = m.transcribe(a, condition_on_previous_text=False, beam_size=5); h = " ".join(x.text.strip() for x in s); d = len(a) / 16000; tot += d
    r = difflib.SequenceMatcher(None, n(t), n(h), autojunk=False)
    diff = [(" ".join(n(t)[a0:a1]), " ".join(n(h)[b0:b1])) for o, a0, a1, b0, b1 in r.get_opcodes() if o != "equal"]
    p = []                                                 # pitch: autocorrelation on loud 40 ms frames
    for k in range(0, len(a) - 1600, 800):
        x = a[k:k + 1600]
        if np.sqrt((x ** 2).mean()) < .03: continue
        ac = np.correlate(x - x.mean(), x - x.mean(), "full")[1599:]; q = 40 + int(np.argmax(ac[40:230]))
        if ac[q] > .45 * ac[0]: p.append(16000 / q)
    wps = len(n(t)) / max(d, .1)
    print(f"{i:8s} {w:6s} {d:5.1f}s {wps:4.1f}w/s f0 {np.median(p) if p else 0:3.0f} peak {np.abs(a).max():.2f}", "OK" if not diff else f"DIFF {diff}", flush=True)
print("total", round(tot, 1), "s")
