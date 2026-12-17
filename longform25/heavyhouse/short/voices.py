import sys, subprocess, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
from eleven_tts import tts
from lines import L, REUSE
TAGS = {"s1_n2": "[dramatic pause] ", "s3_n2": "[tense] ", "s2_n1": "[building] ", "s4_n1": "[warmly] "}
narr = [l for l in L if l[2] == "N"]
for ch, lid, who, text in L:
    if lid in REUSE:
        shutil.copy(ROOT / "vo16" / f"{REUSE[lid]}.wav", HERE / "vo16" / f"{lid}.wav"); continue
    j = [x[1] for x in narr].index(lid)
    mp3 = HERE / "vo" / "eleven" / f"{lid}.mp3"
    tts(TAGS.get(lid, "") + text, "nPczCjzI2devNBz1zQrb", mp3, stability=.5,
        prev=narr[j-1][3] if j else None, nxt=narr[j+1][3] if j+1 < len(narr) else None)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", "44100", "-c:a", "pcm_s16le",
                    str(HERE / "vo16" / f"{lid}.wav")], check=True)
    print(lid, "ok", flush=True)
