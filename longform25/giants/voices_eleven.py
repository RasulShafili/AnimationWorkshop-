"""ElevenLabs VO for giants (approved by the owner 2026-12-24 night: 7,171 characters + tags). python3 voices_eleven.py [ids...]; MOM = Sarah, DAD = Chris, account 2. Rosie is six here: pitched up a little; Dad a little down."""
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
       "MOM": "EXAVITQu4vr4xnSDxMaL", "DAD": "iP95p4xoKVk53GoZ742B"}
STAB = {"N": .5}
PITCH = {"ROSIE": 1.03, "DAD": .94}
TAGS = {k: f"[{v}] " for k, v in {'c01_n1': 'deadpan', 'c01_n2': 'amused', 'c01_r1': 'teasing, loud', 'c01_n3': 'warm', 'c01_n4': 'deadpan', 'c01_n5': 'low', 'c02_n1': 'warm', 'c02_d1': 'pretending to be surprised', 'c02_n2': 'dry', 'c02_n3': 'embarrassed', 'c02_n4': 'proud', 'c02_n5': 'amused', 'c02_r1': 'outraged', 'c02_b1': 'amused', 'c02_n6': 'softly', 'c02_b2': 'curious', 'c02_d2': 'nervous', 'c02_n7': 'bright', 'c03_n1': 'puzzled', 'c03_n2': 'amazed', 'c03_b1': 'overjoyed', 'c03_o1': 'baffled', 'c03_n3': 'deadpan', 'c03_n4': 'dry', 'c03_n5': 'softly', 'c03_n6': 'moved', 'c03_n7': 'warm', 'c03_o2': 'gently', 'c03_n8': 'quietly', 'c04_n1': 'happy', 'c04_n2': 'proud', 'c04_n3': 'deadpan', 'c04_n4': 'warm', 'c04_n5': 'tense', 'c04_o1': 'whispering, scared', 'c04_n6': 'amused', 'c04_n7': 'ashamed', 'c04_n8': 'quietly', 'c05_n1': 'low', 'c05_n2': 'tense', 'c05_o1': 'scared', 'c05_n3': 'tense', 'c05_b1': 'very quietly', 'c05_n4': 'quietly', 'c05_n5': 'sad', 'c06_n1': 'dry', 'c06_n2': 'curious', 'c06_o1': 'puzzled', 'c06_n3': 'softly', 'c06_n4': 'moved', 'c06_n5': 'ashamed', 'c06_b1': 'tearful', 'c06_n6': 'quietly', 'c06_n7': 'surprised', 'c07_r1': 'shouting, worried', 'c07_n1': 'amused', 'c07_n2': 'alarmed', 'c07_n3': 'tense', 'c07_n4': 'tense', 'c07_n5': 'determined', 'c07_b1': 'shouting', 'c07_n6': 'softly', 'c07_n7': 'tense', 'c07_r2': 'crying, sniffing', 'c07_b2': 'gently', 'c07_n8': 'tense', 'c07_n9': 'amazed', 'c07_b3': 'calm', 'c07_b4': 'calm', 'c07_n10': 'deadpan', 'c07_r3': 'outraged', 'c07_b5': 'warm', 'c07_n11': 'happy', 'c08_n1': 'warm', 'c08_b1': 'quietly', 'c08_d1': 'gently, sad', 'c08_n2': 'softly', 'c08_m1': 'tearful, warm', 'c08_n3': 'moved', 'c08_b2': 'ashamed', 'c08_m2': 'tenderly', 'c08_n4': 'warm', 'c08_n5': 'happy', 'c08_n6': 'amused', 'c08_r1': 'very serious', 'c08_n7': 'warm', 'c08_n8': 'warm'}.items()}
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
