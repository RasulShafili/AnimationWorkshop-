"""ElevenLabs VO for sayno (owner approved the script and said go on, 2026-12-23). python3 voices_eleven.py [ids...] -> vo/eleven/<id>.mp3, vo/<id>.wav, vo16/<id>.wav
Narrator = ERIC, PIZZA = Liam, BAKER = Alice, MIA = Jessica. BEN/OMAR/ROSIE: house voices, account 1, or their copies on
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
       "PIZZA": "TX3LPaxmHKxFdv7VOQHJ", "BAKER": "Xb7hH8MSUJpSbSDYk0k2", "MIA": "cgSgspJ2msm6clMCkdW9"}
STAB = {"N": .5}
PITCH = {}
TAGS = {k: f"[{v}] " for k, v in {'c01_n1': 'amused, confiding',
 'c01_n2': 'delighted',
 'c01_n3': 'amused, happy',
 'c01_n4': 'suddenly serious, low',
 'c01_n5': 'serious, quietly',
 'c01_n6': 'amused',
 'c02_r1': 'flat, bored',
 'c02_n1': 'deadpan',
 'c02_n2': 'deadpan, a little sad',
 'c02_n3': 'deadpan',
 'c02_n4': 'confiding',
 'c02_o1': 'cheerful, kind',
 'c02_n5': 'warmly',
 'c02_n6': 'amused',
 'c02_n7': 'softly, shy',
 'c02_n8': 'softly, hopeful',
 'c02_n9': 'mysterious',
 'c03_b1': 'hopeful',
 'c03_r1': 'cheerful, then confused',
 'c03_n1': 'amused',
 'c03_n2': 'deadpan',
 'c03_n3': 'confiding',
 'c03_b2': 'casual, happy',
 'c03_p1': 'overjoyed',
 'c03_n4': 'deadpan, ominous',
 'c03_n5': 'amused',
 'c03_n6': 'happy, light',
 'c03_n7': 'warmly',
 'c03_o1': 'serious, warm',
 'c03_n8': 'a little worried',
 'c03_p2': 'overjoyed, shouting',
 'c03_n9': 'serious, confiding',
 'c03_n10': 'deadpan',
 'c04_n1': 'light',
 'c04_b1': 'casual',
 'c04_n2': 'amused, then quietly',
 'c04_n3': 'uneasy',
 'c04_n4': 'quietly, shocked',
 'c04_w1': 'exhausted, kind',
 'c04_n5': 'softly',
 'c04_n6': 'quietly, ashamed',
 'c04_n7': 'deadpan',
 'c04_o1': 'serious, gentle',
 'c04_n8': 'bitter, quietly',
 'c04_n9': 'mysterious',
 'c05_n1': 'warmly',
 'c05_n2': 'softly, then stunned',
 'c05_n3': 'quietly, sad',
 'c05_n4': 'deadpan, sad',
 'c05_n5': 'quietly',
 'c05_r1': 'flat, forced',
 'c05_n6': 'sadly',
 'c05_n7': 'tense, lonely',
 'c05_b1': 'scared, quietly',
 'c05_o1': 'too fast, flat',
 'c05_n8': 'quietly, hurt',
 'c05_o2': 'hurt, quietly',
 'c05_n9': 'quick, exciting',
 'c05_b2': 'hurried, casual',
 'c05_n10': 'ominous, quietly',
 'c06_n1': 'quietly',
 'c06_n2': 'hopeful, warm',
 'c06_b1': 'kind, hopeful',
 'c06_n3': 'quiet awe',
 'c06_n4': 'warm, then flat',
 'c06_n5': 'stunned, quietly',
 'c06_n6': 'frightened, urgent',
 'c06_n7': 'flat, chilling',
 'c06_n8': 'whispering',
 'c06_n9': 'sadly',
 'c06_n10': 'softly',
 'c06_r1': 'trembling, forced cheerful',
 'c06_n11': 'ominous',
 'c07_n1': 'urgent',
 'c07_n2': 'bitter, tense',
 'c07_n3': 'urgent, breathless',
 'c07_n4': 'desperate',
 'c07_o1': 'frightened, shouting',
 'c07_n5': 'desperate, fast',
 'c07_n6': 'intense, low',
 'c07_n7': 'deadpan, urgent',
 'c07_n8': 'mysterious, quietly',
 'c07_n9': 'whispering, slowly',
 'c07_b1': 'shouting, desperate',
 'c07_r1': 'shouting, forced',
 'c07_n10': 'building, tense',
 'c07_r2': 'screaming, triumphant',
 'c07_n11': 'quiet awe',
 'c07_n12': 'urgent, building',
 'c07_n13': 'shocked',
 'c07_n14': 'tense, quietly',
 'c07_b2': 'pleading, shouting',
 'c07_o2': 'angry, hurt, shouting',
 'c07_n15': 'quietly',
 'c07_b3': 'sad, honest',
 'c07_o3': 'out of breath, quietly',
 'c07_b4': 'softly, pleading',
 'c07_n16': 'holding breath, quietly',
 'c07_o4': 'warm, out of breath',
 'c08_n1': 'amused, warm',
 'c08_n2': 'amused',
 'c08_n3': 'deadpan',
 'c08_n4': 'amused',
 'c08_n5': 'proud, warm',
 'c08_n6': 'nervous, amused',
 'c08_b1': 'nervous, shy',
 'c08_m1': 'friendly, flat',
 'c08_n7': 'deadpan',
 'c08_m2': 'cheerful',
 'c08_n8': 'warmly',
 'c08_r1': 'deadpan, teasing',
 'c08_n9': 'warm, amused',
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
