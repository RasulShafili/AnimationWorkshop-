"""ElevenLabs VO for strongmom (approved by the owner 2026-12-24 evening: about 7,300 characters). python3 voices_eleven.py [ids...]; MOM = Sarah, the house voice, account 2."""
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
TAGS = {k: f"[{v}] " for k, v in {'c01_n1': 'amused', 'c01_n2': 'deadpan', 'c01_m1': 'sweetly', 'c01_n4': 'amazed', 'c01_n5': 'low', 'c02_n1': 'proud', 'c02_n2': 'thoughtful', 'c02_n3': 'deadpan', 'c02_b1': 'suspicious', 'c02_m1': 'innocent', 'c02_n4': 'softly', 'c02_m2': 'quietly, sad', 'c02_n7': 'deadpan', 'c03_n1': 'bright', 'c03_o1': 'delighted', 'c03_n3': 'amused', 'c03_n4': 'warm', 'c03_n5': 'serious', 'c03_b1': 'pleading', 'c03_n7': 'moved', 'c03_n8': 'uneasy', 'c04_n2': 'cheerful', 'c04_n5': 'proud', 'c04_n6': 'dry', 'c04_n7': 'dry', 'c04_m1': 'warm, hopeful', 'c04_b1': 'distracted', 'c04_n9': 'quietly', 'c05_m1': 'doubtful', 'c05_b1': 'embarrassed', 'c05_n3': 'amazed', 'c05_n4': 'low', 'c05_n5': 'quietly', 'c05_b2': 'impatient', 'c05_n6': 'ashamed', 'c05_r1': 'quietly, angry', 'c06_n1': 'quietly', 'c06_n2': 'sad', 'c06_n5': 'softly', 'c06_n6': 'softly', 'c06_n7': 'sad', 'c06_n8': 'uneasy', 'c07_n1': 'tense', 'c07_n2': 'alarmed', 'c07_n4': 'amazed', 'c07_n5': 'tense', 'c07_b1': 'worried', 'c07_m1': 'strained', 'c07_n7': 'tense', 'c07_n8': 'tense', 'c07_m2': 'strained', 'c07_n9': 'relieved', 'c07_m3': 'strained', 'c07_b2': 'stubborn', 'c07_n10': 'amused', 'c07_b3': 'softly', 'c07_n11': 'quietly', 'c07_m4': 'tearful, exhausted', 'c07_b4': 'tearful', 'c07_n12': 'warm', 'c07_n14': 'quietly', 'c07_n16': 'softly', 'c08_n1': 'warm', 'c08_m1': 'tired, warm', 'c08_n2': 'softly', 'c08_n3': 'baffled', 'c08_m2': 'tenderly', 'c08_n4': 'determined', 'c08_n5': 'happy', 'c08_n6': 'warm', 'c08_n8': 'softly', 'c08_m3': 'pretending to be surprised', 'c08_n9': 'warm'}.items()}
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
