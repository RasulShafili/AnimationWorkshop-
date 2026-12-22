"""ElevenLabs VO for island. python3 voices_eleven.py [ids...] -> vo/eleven/<id>.mp3, vo/<id>.wav (24k float), vo16/<id>.wav (44.1k s16)
Narrator = ERIC (owner pick 2026-12-20). House voices BEN/ROSIE/OMAR; MIA = the Maya voice; TANK = Charlie (deep, energetic);
KAI = Cornelius (wise old man); MS. PARK = Matilda. Each line ONCE; without ids only missing mp3s are generated. Log -> vo_log.txt."""
import sys, subprocess, time
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
from eleven_tts import tts
from lines import L
HERE = Path(__file__).resolve().parent
VID = {"N": "cjVigY5qzO86Huf0OWal", "BEN": "7KFuQ6QildjS2Dsxi5Fz", "OMAR": "DcrNEA3xSROuf66LiMhp", "ROSIE": "LiBiN3P3jwZbBz8WCrA5",
       "MIA": "dvnSEVCQ6vDz61zZEfSd", "TANK": "IKne3meq5aSn9XLyUdCD", "KAI": "2baru8J0e15nxuG3bzXy", "MS. PARK": "XrExE9yKIg1WjnnlVkGX"}
STAB = {"N": .5, "KAI": .5}
PITCH = {}
TAGS = {
 "c01_n1": "[intense, low] ", "c01_n2": "[tense] ", "c01_n3": "[calm, a little smug] ", "c01_n4": "[warm, proud] ", "c01_n5": "[serious, quietly] ", "c01_n6": "[amused] ",
 "c02_n1": "[amused] ", "c02_b1": "[flat, certain] ", "c02_n2": "[deadpan] ", "c02_o1": "[excited] ", "c02_n3": "[warmly] ", "c02_n4": "[softly, warm] ",
 "c02_r1": "[shy, warm] ", "c02_n5": "[deadpan, then sudden] ", "c02_n6": "[urgent] ", "c02_n7": "[quietly] ", "c02_n8": "[slow, awed] ",
 "c02_p1": "[in pain, trying to stay calm] ", "c02_n9": "[softly, amazed] ",
 "c03_n1": "[excited] ", "c03_o1": "[confused] ", "c03_n2": "[deadpan] ", "c03_n3": "[matter-of-fact] ", "c03_n4": "[curious] ", "c03_n5": "[amused] ",
 "c03_n6": "[amused] ", "c03_n7": "[laughing] ", "c03_t1": "[shouting, thrilled] ", "c03_n8": "[excited, amused] ", "c03_n9": "[proud] ",
 "c03_n10": "[softly] ", "c03_m1": "[calm, plain] ", "c03_n11": "[quietly] ", "c03_n12": "[mysterious] ",
 "c04_n1": "[curious, amused] ", "c04_k1": "[dry, amused] ", "c04_n2": "[deadpan] ", "c04_n2b": "[softly] ", "c04_k2": "[calm, wise] ", "c04_b1": "[cocky] ",
 "c04_n3": "[matter-of-fact] ", "c04_n4": "[ominous] ", "c04_n5": "[sadly] ", "c04_n6": "[sadly, quietly] ", "c04_n7": "[ominous] ",
 "c05_n1": "[building, excited] ", "c05_n2": "[tense] ", "c05_n3": "[quietly] ", "c05_n4": "[guilty] ", "c05_b1": "[fake cheerful, announcing] ",
 "c05_n5": "[amused, sad] ", "c05_o1": "[quietly, firm] ", "c05_b2": "[defensive] ", "c05_o2": "[hurt] ", "c05_n6": "[warm] ", "c05_b3": "[cold, dismissive] ",
 "c05_n7": "[sadly] ", "c05_n8": "[sadly, quietly] ", "c05_n9": "[building, a bit manic] ", "c05_n10": "[dark irony] ",
 "c06_n1": "[softly] ", "c06_n2": "[tense] ", "c06_t1": "[angry, hurt] ", "c06_n3": "[sadly] ", "c06_n4": "[very softly] ", "c06_r1": "[hurt, quietly] ",
 "c06_n4b": "[softly] ", "c06_n5": "[sadly] ", "c06_n6": "[softly, slow] ", "c06_n7": "[ominous, low] ",
 "c07_n1": "[intense] ", "c07_n2": "[tense] ", "c07_n3": "[serious, quietly] ", "c07_t1": "[shouting, scared] ", "c07_b1": "[calm, quiet, final] ",
 "c07_n4": "[softly] ", "c07_r1": "[firm, emotional] ", "c07_n5": "[urgent] ", "c07_n6": "[building, amazed] ", "c07_o1": "[shouting, joyful] ",
 "c07_n7": "[fast, focused] ", "c07_n8": "[intense, warm] ", "c07_n8b": "[excited] ", "c07_t2": "[shouting, thrilled] ", "c07_n9": "[triumphant] ",
 "c07_n10": "[calm, informative] ",
 "c08_n1": "[warm, relieved] ", "c08_n2": "[amused, warm] ", "c08_n2b": "[amused] ", "c08_n3": "[warmly] ", "c08_n4": "[softly, amused] ", "c08_n5": "[calm] ",
 "c08_o1": "[excited] ", "c08_n6": "[softly, content] ", "c08_n7": "[warm, emotional] ", "c08_n8": "[warm, thoughtful] ",
}
if __name__ == "__main__":
    only = set(sys.argv[1:])
    force = bool(only)
    narr = [l for l in L if l[2] == "N"]
    used = 0
    for ch, lid, who, text in L:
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
                n = tts(TAGS.get(lid, "") + text, VID[who], mp3, stability=STAB.get(who, .4), prev=prev, nxt=nxt); break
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
