#!/usr/bin/env python3
"""Voice queue for a longform25 project (built 2026-12-03 for the 2–3 videos/day goal).
  python3 pipeline/voices.py <project_dir> all      # gen → post → check → auto-redo bad takes (2 rounds) → post → check
  python3 pipeline/voices.py <project_dir> gen|post|check|redo
Run it in the background right after the script is written; scenes are built on `timeline.py fake` meanwhile.
<project>/lines.py must define L = [(chapter, id, speaker, text)] and
  VOICES = {speaker: dict(ref="narrator.wav", exag=.6, fx=None|"kid"|"old"|"robot", tempo=1.0)}   (ref inside vo/refs/)
Output: vo/<id>.wav (raw Chatterbox), vo16/<id>.wav (fx + trimmed, 44.1 k mono), vo/check.json + vo/check.txt (Whisper report)."""
import os, sys, re, json, subprocess, difflib, importlib.util, shutil
A = "/home/rasul/Desktop/Animations"; CB = f"{A}/tools/chatterbox-venv/bin/python"; WH = f"{A}/tools/whisper-venv/bin/python"
D = os.path.abspath(sys.argv[1]); MODE = sys.argv[2] if len(sys.argv) > 2 else "all"
sp = importlib.util.spec_from_file_location("lines_v", f"{D}/lines.py"); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
VO, V16 = f"{D}/vo", f"{D}/vo16"; os.makedirs(VO, exist_ok=True); os.makedirs(V16, exist_ok=True); os.makedirs(f"{VO}/alt", exist_ok=True)
TX = {i: t for c, i, w, t in M.L}; WHO = {i: w for c, i, w, t in M.L}
def V(i): return {"exag": .6, "fx": None, "tempo": 1.0, **M.VOICES[WHO[i]]}
FX = {None: "", "kid": "rubberband=pitch=1.2:formant=preserved,", "old": "rubberband=pitch=0.9:formant=preserved,atempo=0.95,",
      "robot": "rubberband=pitch=0.92,aecho=0.8:0.7:12:0.35,chorus=0.6:0.8:30:0.3:0.25:2,highpass=f=180,"}


def log(*a): print(*a, flush=True); open(f"{VO}/queue.log", "a").write(" ".join(map(str, a)) + "\n")


def gen(ids, seed=7, split=False):
    if not ids: return
    jobs = []
    for i in ids:
        t = TX[i]; t = "|".join(s for s in re.split(r"(?<=[.?!])\s+", t)) if split else t
        jobs.append(dict(out=f"{VO}/{i}.wav", text=t, ref=f"{VO}/refs/{V(i)['ref']}", exag=V(i)["exag"], cfg=.5))
    jf = f"{VO}/jobs_{seed}.json"; json.dump(jobs, open(jf, "w"), indent=0); log("GEN", len(ids), "lines, seed", seed)
    subprocess.run(f"systemd-inhibit --what=sleep:idle {CB} {A}/tools/chatterbox/batch.py {jf} >> {VO}/batch.log 2>&1",
                   shell=True, env={**os.environ, "SEED": str(seed)})


def post(ids=None):
    for i in ids or TX:
        src = f"{VO}/{i}.wav"
        if not os.path.exists(src): continue
        v = V(i); tm = getattr(M, "LINE_TEMPO", {}).get(i, v["tempo"]); tp = f",atempo={tm}" if tm != 1 else ""   # LINE_TEMPO = {id: .86} in lines.py for one rushed line
        af = (FX[v["fx"]] + "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,"
              "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse" + tp)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", af, "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", f"{V16}/{i}.wav"], check=True)


CHECK = r'''
import sys, json, re, difflib, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8"); jobs = json.load(open(sys.argv[1])); res = {}
n = lambda s: [re.sub(r"[^a-z0-9]", "", w.lower()) for w in s.split() if re.sub(r"[^a-z0-9]", "", w.lower())]
for i, f, text in jobs:
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    segs, _ = m.transcribe(a, condition_on_previous_text=False, language="en"); got = " ".join(s.text for s in segs)
    r = difflib.SequenceMatcher(None, n(text), n(got), autojunk=False).ratio(); res[i] = dict(ratio=round(r, 3), got=got.strip(), dur=round(len(a) / 16000, 2))
json.dump(res, open(sys.argv[2], "w"), indent=1)
'''


def check(ids=None):
    ids = [i for i in (ids or TX) if os.path.exists(f"{V16}/{i}.wav")]
    open(f"{VO}/_check.py", "w").write(CHECK); json.dump([[i, f"{V16}/{i}.wav", TX[i]] for i in ids], open(f"{VO}/_cj.json", "w"))
    subprocess.run([WH, f"{VO}/_check.py", f"{VO}/_cj.json", f"{VO}/_cr.json"], check=True)
    old = json.load(open(f"{VO}/check.json")) if os.path.exists(f"{VO}/check.json") else {}; old.update(json.load(open(f"{VO}/_cr.json")))
    bad = []
    for i in TX:
        if i not in old: continue
        r = old[i]; wps = len(TX[i].split()) / max(r["dur"], .1); r["wps"] = round(wps, 2)
        num = any(ch.isdigit() for ch in r["got"])                 # Whisper writes 2026 for "twenty twenty six" → looser bar
        r["bad"] = r["ratio"] < (.75 if num else .9) or wps < 2 or wps > 4.4
        if r["bad"]: bad.append(i)
    json.dump(old, open(f"{VO}/check.json", "w"), indent=1)
    with open(f"{VO}/check.txt", "w") as fo:
        for i in TX:
            if i in old: r = old[i]; fo.write(f"{'BAD ' if r['bad'] else 'ok  '}{i:14s} {r['ratio']:.2f} {r['wps']:.1f}w/s {r['dur']:5.1f}s | {r['got'] if r['bad'] else ''}\n")
    log("CHECK", len(ids), "lines;", len(bad), "bad:", bad); return bad


def redo(bad, rnd):
    for i in bad:
        if os.path.exists(f"{VO}/{i}.wav"): shutil.move(f"{VO}/{i}.wav", f"{VO}/alt/{i}_r{rnd}.wav")
    gen(bad, seed=7 + 10 * rnd, split=True)


if __name__ == "__main__":
    missing = [i for i in TX if not os.path.exists(f"{VO}/{i}.wav")]
    if MODE in ("gen", "all"): gen(missing)
    if MODE in ("post", "all"): post()
    if MODE == "check": check()
    if MODE == "redo": b = [i for i, r in json.load(open(f"{VO}/check.json")).items() if r["bad"]]; redo(b, 1); post(b); check(b)
    if MODE == "all":
        bad = check()
        for rnd in (1, 2):
            if not bad: break
            redo(bad, rnd); post(bad); bad = check(bad)
        log("DONE. still bad:", bad, "→ listen / pick from vo/alt")
