"""ElevenLabs VO for heavier (plan with voices approved by the owner 2026-12-24). python3 voices_eleven.py [ids...]; MOM = Sarah, the house voice, account 2."""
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
TAGS = {k: f"[{v}] " for k, v in {'c01_n1': 'amused, confiding',
 'c01_b1': 'bored, mouth full',
 'c01_n2': 'amused, proud',
 'c01_n3': 'suddenly serious',
 'c01_n4': 'serious, low',
 'c01_n5': 'amused',
 'c02_n1': 'warmly',
 'c02_n2': 'deadpan',
 'c02_n3': 'softly',
 'c02_b1': 'too quick, light',
 'c02_n4': 'amused',
 'c02_o1': 'cheerful, serious about it',
 'c02_n5': 'bright',
 'c02_n6': 'amused',
 'c02_n7': 'warmly',
 'c02_n8': 'quietly, curious',
 'c02_n9': 'quietly',
 'c02_r1': 'hopeful',
 'c02_b2': 'too quick, hiding something',
 'c02_n10': 'mysterious',
 'c03_n1': 'deadpan',
 'c03_n2': 'amused',
 'c03_o1': 'curious',
 'c03_b1': 'light, too quick',
 'c03_n3': 'mysterious, amused',
 'c03_n4': 'delighted',
 'c03_n5': 'deadpan',
 'c03_n13': 'softly, uneasy',
 'c03_n14': 'quietly, mysterious',
 'c03_n6': 'amused',
 'c03_n8': 'amused',
 'c03_o2': 'proud, explaining',
 'c03_n9': 'deadpan',
 'c03_n10': 'urgent',
 'c03_n11': 'deadpan',
 'c03_b2': 'light, too quick',
 'c03_n12': 'deadpan',
 'c04_n1': 'excited',
 'c04_n2': 'confiding',
 'c04_n3': 'amused',
 'c04_n4': 'happy, warm',
 'c04_n5': 'happy, then quietly',
 'c04_n6': 'very quietly',
 'c04_o1': 'in pain, quietly',
 'c04_n7': 'sad, quietly',
 'c04_n8': 'tense, quietly',
 'c04_n9': 'deadpan, sad',
 'c04_r1': 'worried',
 'c04_n10': 'quietly, shocked',
 'c04_n11': 'sad, firm',
 'c05_n1': 'lonely',
 'c05_n2': 'softly, warm',
 'c05_o1': 'gentle, serious',
 'c05_n4': 'slowly, realising',
 'c05_o2': 'kind, quietly',
 'c05_n5': 'quietly, a little amused',
 'c05_b1': 'flat, hurt',
 'c05_n7': 'quietly, heavy',
 'c05_n8': 'reading aloud, slowly, sad',
 'c06_n1': 'gentle, a little amused',
 'c06_n2': 'uneasy',
 'c06_n3': 'reading, light',
 'c06_n4': 'stunned',
 'c06_n5': 'urgent, fast',
 'c06_n6': 'relieved, breathless',
 'c06_n7': 'ominous',
 'c06_n9': 'shocked, building',
 'c07_n1': 'fast',
 'c07_n2': 'breathless',
 'c07_n3': 'low, dry',
 'c07_n5': 'tense',
 'c07_n6': 'tense, hopeful then afraid',
 'c07_n7': 'urgent',
 'c07_o1': 'shouting, frightened',
 'c07_b1': 'shouting, desperate',
 'c07_n8': 'slowly, quietly',
 'c07_b2': 'quietly, honest',
 'c07_b3': 'shouting, desperate',
 'c07_n9': 'building',
 'c07_o2': 'shouting, determined',
 'c07_n10': 'building, triumphant',
 'c07_n11': 'intense, urgent',
 'c07_b4': 'shouting, crying',
 'c07_n12': 'very quietly',
 'c07_n13': 'slowly, building',
 'c07_n14': 'breathless, relieved',
 'c07_n15': 'softly, moved',
 'c07_n16': 'warm, slowly',
 'c07_n17': 'quietly',
 'c07_r1': 'gentle, matter of fact',
 'c07_n18': 'softly, confused',
 'c07_r2': 'softly, kind',
 'c07_b5': 'confused, tearful',
 'c07_r3': 'deadpan',
 'c07_n19': 'happy, moved',
 'c08_n1': 'amused, warm',
 'c08_n2': 'amused',
 'c08_n3': 'deadpan',
 'c08_n4': 'happy',
 'c08_n5': 'honest, warm',
 'c08_n6': 'warmly',
 'c08_n7': 'light',
 'c08_m1': 'too quick, tired, light',
 'c08_n8': 'mysterious, amused',
 'c08_n9': 'warm',
 'c08_n10': 'warm, thoughtful'}.items()}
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
