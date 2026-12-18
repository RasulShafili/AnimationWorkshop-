"""ElevenLabs VO for ninjavalley. python3 voices_eleven.py [ids...] -> vo/eleven/<id>.mp3, vo/<id>.wav (24k float), vo16/<id>.wav (44.1k s16)
Same house voices as heavyhouse. HANA = ElevenLabs library voice "Nana Margaret - Little Old Lady" (xIzR6egd3S3LJZbVW0c1,
warm elderly American/Canadian woman), used directly by id (the API key has no voices_write, so it is not added to the account).
v2 (2026-12-18): JUN (Master Jun, a man) = "Cornelius - Wise & Heartwarming Old Man" 2baru8J0e15nxuG3bzXy.
Budget (2026-12-18): ~24k chars left this month; this film ≤ 10k incl. tags. Without ids: generates only missing mp3s.
Log of every call (chars) -> vo_log.txt."""
import sys, subprocess, time
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
from eleven_tts import tts
from lines import L
HERE = Path(__file__).resolve().parent
VID = {"N": "nPczCjzI2devNBz1zQrb",        # Brian (house narrator)
       "MOM": "EXAVITQu4vr4xnSDxMaL",      # Sarah
       "NEWS": "onwK4e9ZLuTAKqWW03F9",     # Daniel
       "HANA": "xIzR6egd3S3LJZbVW0c1",     # Nana Margaret (library) — v1 old master (unused since v2)
       "JUN": "2baru8J0e15nxuG3bzXy",      # v2: Cornelius - Wise & Heartwarming Old Man (library, used by id)
       "BEN": "7KFuQ6QildjS2Dsxi5Fz", "MAYA": "dvnSEVCQ6vDz61zZEfSd", "OMAR": "DcrNEA3xSROuf66LiMhp",
       "ROSIE": "LiBiN3P3jwZbBz8WCrA5"}
STAB = {"N": .5, "HANA": .5, "JUN": .5}
TAGS = {
 # c01 hook
 "c01_n0": "[intrigued] ", "c01_r1": "[shocked, shouting] ", "c01_m1": "[worried, gently] ", "c01_b1": "[calm, proud] ",
 "c01_b2": "[warmly] ", "c01_r2": "[hurt, quietly] ", "c01_n1": "[curious] ", "c01_n2": "[mysterious] ",
 "c01_n3": "[intrigued] ", "c01_n4": "[curious] ", "c01_n5": "[ominous] ",
 # c02
 "c02_n1": "[amused] ", "c02_n2": "[deadpan] ", "c02_n3": "[amused] ", "c02_r1": "[smug] ", "c02_n4": "[amused] ",
 "c02_y1": "[concerned] ", "c02_b1": "[embarrassed] ", "c02_o1": "[deadpan] ", "c02_n5": "[warmly] ",
 "c02_r2": "[teasing, warm] ", "c02_n6": "[softly] ", "c02_n7": "[mysterious] ", "c02_n8": "[awed] ",
 "c02_o2": "[sleepy, scared] ", "c02_n9": "[amused] ",
 # c03 valley
 "c03_n1": "[awed] ", "c03_n2": "[amused] ", "c03_h1": "[dry, unimpressed] ", "c03_h2": "[wise, firm] ",
 "c03_n3b": "[warmly] ", "c03_n4": "[amused] ", "c03_n5": "[warmly] ", "c03_n6": "[mysterious] ",
 "c03_n7": "[building] ", "c03_n8": "[impressed] ", "c03_n8b": "[amused] ", "c03_n9": "[awed] ", "c03_n10": "[amused] ",
 "c03_n11": "[softly] ", "c03_n5b": "[amused] ", "c03_n8c": "[building] ", "c03_n9b": "[amused] ", "c03_n12": "[softly] ", "c03_h3": "[proud, warm] ", "c03_h4": "[serious, gently] ",
 # c04 back home
 "c04_n2": "[amused] ", "c04_n3": "[deadpan] ", "c04_n4": "[excited] ", "c04_n5": "[excited] ", "c04_n6": "[amused] ",
 "c04_y1": "[impressed, suspicious] ", "c04_b1": "[shy] ", "c04_n7": "[warmly] ", "c04_n7b": "[amused] ",
 "c04_n8": "[ominous] ", "c04_n8b": "[tense] ", "c04_n9": "[tense] ", "c04_n10": "[excited] ", "c04_tv": "[excited announcer] ",
 # c05 the turn
 "c05_n1": "[serious] ", "c05_n2": "[serious] ", "c05_n3": "[tense] ", "c05_n4": "[tense] ",
 "c05_n5": "[tense] ", "c05_n6": "[sadly] ", "c05_tv": "[grave] ", "c05_y1": "[shocked, quietly] ",
 "c05_b1": "[cold, defensive] ", "c05_n7": "[sadly] ",
 # c06 cost
 "c06_n1": "[deadpan] ", "c06_o1": "[serious, pleading] ", "c06_b1": "[cold, stubborn] ", "c06_n2": "[ominous] ",
 "c06_n3": "[sadly] ", "c06_n4b": "[intense] ", "c06_n4": "[sadly] ", "c06_n5": "[sadly] ", "c06_o2": "[hopeful, unsure] ",
 "c06_b2": "[polite, blank] ", "c06_n6": "[sadly] ", "c06_n7": "[warmly] ", "c06_n8": "[sadly] ",
 "c06_n9": "[sadly] ", "c06_r1": "[hurt, holding back tears] ", "c06_n10": "[sadly] ",
 # c07 low point -> climax
 "c07_n1": "[building] ", "c07_n2": "[sadly] ", "c07_n3": "[sadly] ", "c07_n4": "[ominous] ",
 "c07_n5": "[intense] ", "c07_tv": "[panicked, shouting] ", "c07_n6": "[tense] ", "c07_n7": "[emotional] ",
 "c07_n8": "[intense] ", "c07_n9": "[emotional] ", "c07_b1": "[emotional, whispering] ",
 "c07_n10": "[emotional] ", "c07_r1": "[crying, laughing] ", "c07_n11": "[tense] ", "c07_h1": "[serious, gently] ",
 "c07_n12": "[softly] ", "c07_h2": "[sad, tender] ", "c07_h3": "[warm, smiling] ", "c07_n13": "[intense] ",
 "c07_b2": "[determined, shouting] ", "c07_n14": "[emotional] ", "c07_n15": "[triumphant] ",
 "c07_o1": "[straining, cheerful] ", "c07_n16": "[warmly] ", "c07_n17": "[joyful] ",
 # c08 now
 "c08_n1": "[warmly] ", "c08_n2": "[amused] ", "c08_n3": "[warmly] ", "c08_n4": "[warmly] ",
 "c08_y1": "[laughing, teasing] ", "c08_n5": "[amused] ", "c08_n6": "[softly] ", "c08_n7": "[amused] ",
 "c08_b1": "[warmly, smiling] ", "c08_r1": "[warmly, smiling] ", "c08_n8": "[warmly] ",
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
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", "24000", "-c:a", "pcm_f32le", str(HERE / "vo" / f"{lid}.wav")], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", "44100", "-c:a", "pcm_s16le", str(HERE / "vo16" / f"{lid}.wav")], check=True)
        print(lid, who, "ok", flush=True)
    print("chars", used)
