"""ElevenLabs VO for midnight (approved by the owner 2026-12-24 night: about 7,150 characters). python3 voices_eleven.py [ids...]; MOM = Sarah, the house voice, account 2."""
import sys, subprocess, time
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
from eleven_tts import tts
from lines import L
HERE = Path(__file__).resolve().parent
import json
_c = Path(__file__).with_name("voice_ids_acc2.json")
_c = json.loads(_c.read_text()) if _c.exists() else {}
VID = {"N": "cjVigY5qzO86Huf0OWal", "BEN": _c.get("BEN"), "OMAR": _c.get("OMAR"), "ROSIE": _c.get("ROSIE"),
       "MOM": "EXAVITQu4vr4xnSDxMaL"}
STAB = {"N": .5}
PITCH = {}
TAGS = {k: f"[{v}] " for k, v in {'c01_n1': 'amused', 'c01_b1': 'bored', 'c01_o1': 'baffled', 'c01_n3': 'serious', 'c01_n5': 'low', 'c02_b1': 'deadpan', 'c02_n2': 'deadpan', 'c02_r1': 'dry', 'c02_o1': 'proud', 'c02_n10': 'uneasy', 'c03_n1': 'bright', 'c03_o1': 'cheerful', 'c03_n7': 'deadpan', 'c03_o2': 'shy', 'c04_n1': 'uneasy', 'c04_b1': 'whispers', 'c04_n6': 'quietly', 'c04_b2': 'hesitant', 'c04_o1': 'amazed', 'c04_n8': 'sad', 'c05_n3': 'tense', 'c05_n4': 'quietly', 'c05_o1': 'hurt', 'c05_o2': 'sad', 'c05_n6': 'sad', 'c05_o3': 'quietly, hurt', 'c05_n7': 'sad', 'c06_n1': 'sad', 'c06_n7': 'moved', 'c07_o1': 'nervous', 'c07_n4': 'quietly', 'c07_b1': 'ashamed', 'c07_b2': 'tearful', 'c07_n6': 'tense', 'c07_o2': 'tearful', 'c07_n7': 'softly', 'c07_n8': 'softly', 'c07_n11': 'quietly', 'c07_b3': 'curious', 'c07_o3': 'moved', 'c07_o4': 'whispers', 'c07_n14': 'delighted', 'c08_b1': 'sleepy', 'c08_o1': 'sleepy', 'c08_n7': 'uneasy', 'c08_b2': 'warm', 'c08_n10': 'warm'}.items()}
SAY = {}      # spoken text where the script spelling is misread
L_ORDER = sorted(L, key=lambda l: l[2] == "N")
if __name__ == "__main__":
    only = set(sys.argv[1:])
    force = bool(only)
    narr = [l for l in L if l[2] == "N"]
    used = 0
    for ch, lid, who, text in L_ORDER:
        if only and lid not in only: continue
        if not VID.get(who): print(lid, who, "WAITS for a voice", flush=True); continue
        mp3 = HERE / "vo" / "eleven" / f"{lid}.mp3"
        if mp3.exists() and not force: continue
        prev = nxt = None
        if who == "N":
            j = [x[1] for x in narr].index(lid)
            prev = narr[j - 1][3] if j else None
            nxt = narr[j + 1][3] if j + 1 < len(narr) else None
        for k in range(3):
            try:
                n = tts(TAGS.get(lid, "") + SAY.get(lid, text), VID[who], mp3, stability=STAB.get(who, .4), prev=prev, nxt=nxt); break
            except Exception as e:                                    # network hiccup: retry, never loop forever
                print(lid, "retry", type(e).__name__, flush=True); time.sleep(5)
        else:
            print(lid, "FAILED", flush=True); continue
        used += n
        with open(HERE / "vo_log.txt", "a") as f: f.write(f"{time.strftime('%F %T')} {lid} {who} {n}\n")
        (HERE / "vo16").mkdir(exist_ok=True)
        af = ["-af", f"asetrate=44100*{PITCH[who]},aresample=44100,atempo={1/PITCH[who]:.4f}"] if who in PITCH else []
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), *af, "-ac", "1", "-ar", "24000", "-c:a", "pcm_f32le", str(HERE / "vo" / f"{lid}.wav")], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), *af, "-ac", "1", "-ar", "44100", "-c:a", "pcm_s16le", str(HERE / "vo16" / f"{lid}.wav")], check=True)
        print(lid, who, "ok", flush=True)
    print("chars", used)
