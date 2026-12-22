"""ElevenLabs VO for lastplace (owner approved the story 2026-12-22). python3 voices_eleven.py [ids...] -> vo/eleven/<id>.mp3, vo/<id>.wav, vo16/<id>.wav
Narrator = ERIC. House voices BEN/ROSIE/OMAR; DAD = Brian (calm, deep); COACH = Bill (older, dry); DOT = Lily (British).
Dialogue is generated first: the house voices live only on ElevenLabs account 1. Without ids only missing mp3s are made."""
import sys, subprocess, time
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
from eleven_tts import tts
from lines import L
HERE = Path(__file__).resolve().parent
VID = {"N": "cjVigY5qzO86Huf0OWal", "BEN": "7KFuQ6QildjS2Dsxi5Fz", "OMAR": "DcrNEA3xSROuf66LiMhp", "ROSIE": "LiBiN3P3jwZbBz8WCrA5",
       "DAD": "nPczCjzI2devNBz1zQrb", "COACH": "pqHfZKP75CvOlQylNhV4", "DOT": "pFZP5JQG7iQjIQuC4Bku"}
STAB = {"N": .5}
PITCH = {}
TAGS = {k: f"[{v}] " for k, v in {'c01_n1': 'intense, low',
 'c01_n2': 'calm, mysterious',
 'c01_n3': 'quiet awe',
 'c01_n4': 'tense, tired',
 'c01_n5': 'serious, quietly',
 'c01_n6': 'whispering, tense',
 'c01_n7': 'amused',
 'c02_n1': 'deadpan',
 'c02_c1': 'shouting, dry',
 'c02_o1': 'shouting, panicked',
 'c02_n2': 'amused',
 'c02_n3': 'confiding',
 'c02_n4': 'tense, then warm',
 'c02_n5': 'deadpan, tired',
 'c02_n6': 'warmly',
 'c02_n7': 'amused',
 'c02_n9': 'warm, proud',
 'c02_r1': 'curious, gentle',
 'c02_b1': 'careful',
 'c02_r2': 'firm, gentle',
 'c02_n10': 'softly',
 'c03_n1': 'excited',
 'c03_n2': 'deadpan',
 'c03_n3': 'amused',
 'c03_o1': 'shouting, panicked',
 'c03_n4': 'amused',
 'c03_n5': 'deadpan',
 'c03_n6': 'softly, lonely',
 'c03_n7': 'amused, a little sad',
 'c03_n8': 'softly',
 'c03_b1': 'quietly, honest',
 'c03_n9': 'mysterious',
 'c03_n10': 'amused',
 'c03_n11': 'ominous',
 'c04_n1': 'tense',
 'c04_n2': 'deadpan',
 'c04_n3': 'urgent',
 'c04_n4': 'light',
 'c04_n5': 'ominous',
 'c04_n6': 'quietly',
 'c04_n7': 'sadly',
 'c04_p1': 'hurt, kind',
 'c04_n7b': 'ashamed, quietly',
 'c04_n8': 'guilty, quietly',
 'c04_n9': 'ominous',
 'c05_n1': 'amused',
 'c05_c1': 'dry, firm',
 'c05_n2': 'warm, amused',
 'c05_n3': 'excited',
 'c05_o0': 'shouting, overjoyed',
 'c05_n4': 'building',
 'c05_n5': 'torn, quietly',
 'c05_n6': 'very quietly',
 'c05_n7': 'sadly',
 'c05_o1': 'hurt, quietly',
 'c05_b1': 'quietly',
 'c05_o2': 'sad, honest',
 'c05_n8': 'softly',
 'c05_n9': 'ominous',
 'c06_n1': 'weary, amused',
 'c06_n2': 'tense',
 'c06_n3': 'urgent',
 'c06_n4': 'desperate',
 'c06_n6': 'relieved, quietly',
 'c06_r1': 'hurt, quietly',
 'c06_b1': 'flat, ashamed',
 'c06_n7': 'sadly',
 'c06_n8': 'softly',
 'c06_d1': 'weak, warm, amused',
 'c06_n9': 'stunned, softly',
 'c06_d2': 'calm, warm',
 'c06_n10': 'warmly',
 'c07_n1': 'bright, building',
 'c07_n2': 'tense',
 'c07_n3': 'ominous',
 'c07_n4': 'intense, low',
 'c07_n5': 'desperate, quietly',
 'c07_n6': 'whispering, amazed',
 'c07_r1': 'out of breath, teasing',
 'c07_n7': 'amazed, warm',
 'c07_r1b': 'proud, teasing',
 'c07_b1': 'stunned',
 'c07_r2': 'laughing, exasperated',
 'c07_r3': 'serious, quietly',
 'c07_b2': 'calm, decided',
 'c07_n9': 'building',
 'c07_n10': 'triumphant',
 'c07_n11': 'warm',
 'c07_n12': 'amused, warm',
 'c07_n13': 'building, softly',
 'c07_n14': 'quiet awe',
 'c07_n15': 'amused, relieved',
 'c07_o1': 'shouting, overjoyed',
 'c07_n16': 'warm, triumphant',
 'c07_c1': 'gruff, moved',
 'c08_n1': 'warm, amused',
 'c08_n2': 'warmly',
 'c08_n3': 'warmly, amused',
 'c08_n4': 'bright',
 'c08_n4b': 'warm, amused',
 'c08_n5': 'warmly',
 'c08_n6': 'very softly',
 'c08_r1': 'teasing',
 'c08_b1': 'deadpan',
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
