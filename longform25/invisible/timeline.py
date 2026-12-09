"""vo16 → out/global.json (line times), out/words.json ([t0, t1, word]), out/env.json (mouth envelope per line, 30 fps), out/vo_only.wav
   python3 timeline.py [fake]"""
import sys, os, json, subprocess, numpy as np
from lines import L
D = os.path.dirname(os.path.abspath(__file__)); O = f"{D}/out"; FAKE = "fake" in sys.argv; HYB = "hybrid" in sys.argv; LEAD, GAP, CGAP = .7, .45, .85
EXTRA = {}   # silent action beats after a line: {line_id: seconds}   # silent action beats after a line
os.makedirs(O, exist_ok=True)
def dur(i):
    if FAKE or (HYB and not os.path.exists(f"{D}/vo16/{i}.wav")): return .3 + len([t for c, j, w, t in L if j == i][0].split()) / 2.75
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{D}/vo16/{i}.wav"], capture_output=True, text=True).stdout)
lines, t, prev = [], LEAD, None
for c, i, w, tx in L:
    if prev and prev != c: t += CGAP
    d = dur(i); lines.append(dict(id=i, ch=c, t0=round(t, 3), t1=round(t + d, 3), who=None if w == "N" else w)); t += d + EXTRA.get(i, 0) + GAP; prev = c
total = round(t + 1.2, 2)
json.dump(dict(total=total, lines=lines), open(f"{O}/global.json", "w"), indent=1); TX = {i: t for c, i, w, t in L}
env = {}
if FAKE:
    W = []
    for l in lines:
        ws = TX[l["id"]].split(); n = sum(len(w) + 1 for w in ws); a = l["t0"]
        for w in ws: b = a + (l["t1"] - l["t0"]) * (len(w) + 1) / n; W.append([a, b, w]); a = b
elif HYB:                                          # preview: real lengths where a voice exists, words spread by letters, no Whisper
    from scipy.io import wavfile; W = []
    for l in lines:
        ws = TX[l['id']].split(); n = sum(len(w) + 1 for w in ws); a = l['t0']
        for w in ws: b = a + (l['t1'] - l['t0']) * (len(w) + 1) / n; W.append([a, b, w]); a = b
        if os.path.exists(f"{D}/vo16/{l['id']}.wav") and l['who']:
            sr, y = wavfile.read(f"{D}/vo16/{l['id']}.wav"); y = y.astype(float) / 32768; hop = sr // 30
            e = [float(np.sqrt(np.mean(y[k:k + hop] ** 2))) for k in range(0, len(y), hop)]; mx = max(e) or 1; env[l['id']] = [round(x / mx, 2) for x in e]
else:
    from scipy.io import wavfile
    SR = 44100; v = np.zeros(int(total * SR) + SR)
    for l in lines:
        sr, y = wavfile.read(f"{D}/vo16/{l['id']}.wav"); y = y.astype(float) / 32768; a = int(l["t0"] * SR); v[a:a + len(y)] += y
        if l["who"]:
            hop = sr // 30; e = [float(np.sqrt(np.mean(y[k:k + hop] ** 2))) for k in range(0, len(y), hop)]; m = max(e) or 1; env[l["id"]] = [round(x / m, 2) for x in e]
    wavfile.write(f"{O}/vo_only.wav", SR, (v / np.abs(v).max() * 30000).astype(np.int16))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{O}/vo_only.wav", "-ar", "16000", "-ac", "1", "-f", "f32le", f"{O}/vo16k.raw"], check=True)
    r = subprocess.run(["/home/rasul/Desktop/Animations/tools/whisper-venv/bin/python", "/home/rasul/Desktop/Animations/tools/align_lines.py", D], capture_output=True, text=True, check=True); print(r.stdout[-400:]); W = json.load(open(f"{O}/words.json"))
json.dump(W, open(f"{O}/words.json", "w")); json.dump(env, open(f"{O}/env.json", "w"))
print("TOTAL", total, "s =", round(total / 60, 2), "min,", len(W), "words")
