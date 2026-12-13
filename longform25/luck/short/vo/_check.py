
import sys, json, re, difflib, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8"); jobs = json.load(open(sys.argv[1])); res = {}
n = lambda s: [re.sub(r"[^a-z0-9]", "", w.lower()) for w in s.split() if re.sub(r"[^a-z0-9]", "", w.lower())]
for i, f, text in jobs:
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    segs, _ = m.transcribe(a, condition_on_previous_text=False, language="en"); got = " ".join(s.text for s in segs)
    r = difflib.SequenceMatcher(None, n(text), n(got), autojunk=False).ratio(); res[i] = dict(ratio=round(r, 3), got=got.strip(), dur=round(len(a) / 16000, 2))
json.dump(res, open(sys.argv[2], "w"), indent=1)
