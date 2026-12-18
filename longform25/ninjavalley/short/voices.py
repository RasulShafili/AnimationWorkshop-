"""ElevenLabs Brian (film narrator) for the Short. New chars only for lines not in REUSE/JOIN. python3 short/voices.py [ids]"""
import sys, subprocess, shutil, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven"); sys.path.insert(0, str(HERE))
from eleven_tts import tts
from lines import L, REUSE, JOIN
TAGS = {"s1_n1": "[mysterious] ", "s1_n2": "[dramatic pause] ", "s3_n1": "[building] ", "s4_n1": "[amused] ",
        "s5_n1": "[tense] "}
want = sys.argv[1:]
narr = [l for l in L if l[2] == "N" and l[1] not in REUSE and l[1] not in JOIN]
for ch, lid, who, text in L:
    if want and lid not in want:
        continue
    out = HERE / "vo16" / f"{lid}.wav"
    if lid in REUSE:
        shutil.copy(ROOT / "vo16" / f"{REUSE[lid]}.wav", out); continue
    if lid in JOIN:
        a, b = (HERE / "vo16" / f"{x}.wav" for x in JOIN[lid])
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(a), "-f", "lavfi", "-t", "0.25", "-i",
                        "anullsrc=r=44100:cl=mono", "-i", str(b), "-filter_complex",
                        "[0:a]aformat=s16:44100:mono[a];[1:a]aformat=s16:44100:mono[b];[2:a]aformat=s16:44100:mono[c];[a][b][c]concat=n=3:v=0:a=1", "-c:a", "pcm_s16le", str(out)], check=True); continue
    mp3 = HERE / "vo" / "eleven" / f"{lid}.mp3"
    if not mp3.exists() or lid in want:
        j = [x[1] for x in narr].index(lid)
        tts(TAGS.get(lid, "") + text, "nPczCjzI2devNBz1zQrb", mp3, stability=.5,
            prev=narr[j-1][3] if j else None, nxt=narr[j+1][3] if j + 1 < len(narr) else None)
        with open(ROOT / "vo_log.txt", "a") as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} SHORT {lid} N {len(TAGS.get(lid, '') + text)}\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", "44100", "-c:a", "pcm_s16le",
                    str(out)], check=True)
    print(lid, "ok", flush=True)
