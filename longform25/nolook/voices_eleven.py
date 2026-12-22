"""ElevenLabs VO for nolook (owner started the film 2026-12-22). python3 voices_eleven.py [ids...] -> vo/eleven/<id>.mp3, vo/<id>.wav, vo16/<id>.wav
Narrator = ERIC, MAX = Will (clear, polite), ALDER = Bill (soft, old). BEN/OMAR/ROSIE: house voices, account 1, or their copies on
OMAR = premade Harry (the copied Omar voice asks for verification). account 2 (voice_ids_acc2.json, made by clone_voices.py; needs voices_write on key 2). Without ids only missing mp3s are made."""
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
       "MAX": "bIHbv24MWmeRgasZH58o", "ALDER": "pqHfZKP75CvOlQylNhV4"}
STAB = {"N": .5}
PITCH = {}
TAGS = {k: f"[{v}] " for k, v in {'c01_n1': 'intense, low',
 'c01_n2': 'calm, mysterious',
 'c01_n3': 'deadpan',
 'c01_n4': 'tense, tired',
 'c01_n5': 'serious, quietly',
 'c01_n6': 'amused',
 'c02_n1': 'deadpan',
 'c02_o1': 'shouting, panicked',
 'c02_n2': 'warmly',
 'c02_n3': 'confiding',
 'c02_n4': 'building',
 'c02_n5': 'deadpan, a little sad',
 'c02_n5b': 'amused',
 'c02_n6': 'deadpan',
 'c02_n7': 'warmly',
 'c02_n8': 'softly',
 'c02_r1': 'sad, gentle',
 'c02_b1': 'quietly, honest',
 'c02_n9': 'ominous',
 'c03_n1': 'quiet awe',
 'c03_n2': 'amused, happy',
 'c03_n3': 'light',
 'c03_n4': 'deadpan',
 'c03_n5': 'amused',
 'c03_n6': 'amused',
 'c03_n7': 'amused, a little sad',
 'c03_n8': 'amused',
 'c03_n9': 'mysterious',
 'c03_n10': 'deadpan',
 'c03_m1': 'polite, curious',
 'c03_n11': 'deadpan',
 'c03_n12': 'ominous',
 'c04_n1': 'tense',
 'c04_n2': 'softly, tense',
 'c04_a1': 'whispering, amazed',
 'c04_n3': 'ominous',
 'c04_n4': 'stunned, quietly',
 'c04_n5': 'sadly',
 'c04_n6': 'quietly',
 'c04_b1': 'quietly, honest',
 'c04_n7': 'deadpan',
 'c04_n8': 'sadly, then curious',
 'c05_n1': 'mysterious',
 'c05_r1': 'stunned, quietly',
 'c05_r1b': 'firm, determined',
 'c05_n3': 'tense',
 'c05_r2': 'nervous, brave',
 'c05_n4': 'quiet awe',
 'c05_n5': 'building, amazed',
 'c05_n6': 'ominous',
 'c05_n7': 'deadpan',
 'c05_n8': 'sadly',
 'c05_n9': 'mysterious',
 'c05_n10': 'sadly',
 'c06_n1': 'softly, sad',
 'c06_n2': 'quietly',
 'c06_b1': 'flat, ashamed',
 'c06_n3': 'stunned, quietly',
 'c06_n4': 'bitter, amused',
 'c06_o1': 'hurt, quietly',
 'c06_b2': 'quietly',
 'c06_o2': 'sad, honest',
 'c06_n5': 'sadly',
 'c06_r1': 'hurt, quietly',
 'c06_n6': 'very quietly',
 'c06_n7': 'sadly',
 'c06_n8': 'building',
 'c06_n9': 'lonely',
 'c06_n10': 'ominous',
 'c07_n1': 'urgent',
 'c07_n2': 'tense',
 'c07_n3': 'intense, low',
 'c07_b1': 'pleading',
 'c07_n4': 'tense',
 'c07_n5': 'quietly, desperate',
 'c07_n6': 'surprised',
 'c07_m1': 'ashamed, serious',
 'c07_n7': 'quiet awe',
 'c07_m2': 'firm, loud',
 'c07_n8': 'softly, building',
 'c07_n9': 'whispering, tense',
 'c07_n10': 'deadpan',
 'c07_n11': 'amused',
 'c07_o1': 'shouting, overjoyed',
 'c07_n12': 'triumphant',
 'c07_n13': 'tense',
 'c07_b2': 'shouting, desperate',
 'c07_n14': 'tense, quietly',
 'c07_n15': 'whispering',
 'c07_n16': 'quiet awe',
 'c08_n1': 'softly',
 'c08_n2': 'warm, moved',
 'c08_n3': 'amused',
 'c08_n4': 'warmly',
 'c08_n5': 'warm, amused',
 'c08_n6': 'softly',
 'c08_r1': 'whispering, happy',
 'c08_b1': 'warm, teasing',
 'c08_n7': 'warm, thoughtful'}.items()}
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
