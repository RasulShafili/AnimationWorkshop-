"""ElevenLabs VO for learnall. python3 voices_eleven.py [ids...] -> vo/eleven/<id>.mp3, vo/<id>.wav (24k float), vo16/<id>.wav (44.1k s16)
Same house voices as ninjavalley/heavyhouse (narrator Brian, BEN/ROSIE/OMAR/MAYA designed WIV voices, MOM Sarah, NEWS Daniel = male
anchor -> draw the NEWS anchor as a MAN). New: DAD = Chris (warm adult man), MRS. KIM = Nana Margaret (library, elderly woman),
HOST = Charlie (energetic man). LILY / COACH / KYLE have no lines.
Budget (2026-12-19): ~18k chars left this month; this film <= 11k incl. tags (script 7.5k). Each line ONCE; without ids only
missing mp3s are generated. Log of every call (chars) -> vo_log.txt."""
import sys, subprocess, time
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
from eleven_tts import tts
from lines import L
HERE = Path(__file__).resolve().parent
VID = {"N": "nPczCjzI2devNBz1zQrb",        # Brian (house narrator)
       "MOM": "EXAVITQu4vr4xnSDxMaL",      # Sarah
       "NEWS": "onwK4e9ZLuTAKqWW03F9",     # Daniel (male anchor)
       "DAD": "iP95p4xoKVk53GoZ742B",      # Chris (warm adult man)
       "MRS. KIM": "xIzR6egd3S3LJZbVW0c1", # Nana Margaret (library, elderly woman)
       "HOST": "IKne3meq5aSn9XLyUdCD",     # Charlie (energetic man)
       "BEN": "7KFuQ6QildjS2Dsxi5Fz", "MAYA": "dvnSEVCQ6vDz61zZEfSd", "OMAR": "DcrNEA3xSROuf66LiMhp",
       "ROSIE": "LiBiN3P3jwZbBz8WCrA5"}
STAB = {"N": .5, "MRS. KIM": .5, "DAD": .5}
TAGS = {  # POWERS script v3 (2026-12-19)
 "c01_r1": "[stunned, whispering] ", "c01_n1": "[intrigued] ", "c01_n2": "[mysterious] ", "c01_n3": "[ominous] ",
 "c01_n4": "[curious] ", "c01_n5": "[intrigued] ", "c01_n6": "[building] ",
 "c02_n1": "[amused] ", "c02_n2": "[deadpan] ", "c02_r1": "[teasing] ", "c02_n3": "[deadpan] ", "c02_n4": "[softly] ",
 "c02_n5": "[sadly] ", "c02_m1": "[gently] ", "c02_b1": "[flat] ", "c02_n6": "[deadpan] ", "c02_n6b": "[softly] ",
 "c02_n7": "[curious] ", "c02_n8": "[mysterious] ", "c02_n9": "[amused] ", "c02_r2": "[shocked] ", "c02_b2": "[casual] ",
 "c02_n10": "[warmly] ", "c02_b3": "[excited] ", "c02_o1": "[cheerful] ", "c02_n11": "[deadpan] ", "c02_o2": "[laughing] ",
 "c03_n1": "[excited] ", "c03_n2": "[amused] ", "c03_n3": "[deadpan] ", "c03_n4": "[awed] ", "c03_n5": "[curious] ",
 "c03_n6": "[amused] ", "c03_n7": "[amused] ", "c03_y1": "[excited] ", "c03_n8": "[tense] ", "c03_n9": "[intense] ",
 "c03_n9b": "[amused] ", "c03_n10": "[excited] ", "c03_n11": "[serious] ", "c03_n12": "[ominous] ",
 "c04_n1": "[tense] ", "c04_n2": "[tense] ", "c04_b1": "[cocky] ", "c04_n3": "[serious] ", "c04_n4": "[intense] ",
 "c04_n4b": "[quietly] ", "c04_n5": "[tense] ", "c04_n6": "[ominous] ", "c04_n7": "[tense] ", "c04_n8": "[sadly] ",
 "c04_n9": "[sadly] ", "c04_nw1": "[serious news anchor] ",
 "c05_n1": "[building] ", "c05_n2": "[excited] ", "c05_n3": "[tired] ", "c05_n4": "[softly] ", "c05_n5": "[sadly] ",
 "c05_n6": "[sadly] ", "c05_o1": "[hurt, quietly] ", "c05_b1": "[defensive] ", "c05_o2": "[hurt, dry] ",
 "c05_n7": "[softly] ", "c05_n8": "[sadly] ",
 "c06_n1": "[deadpan] ", "c06_m1": "[gently, amused] ", "c06_n2": "[excited] ", "c06_n3": "[softly] ", "c06_n4": "[tense] ",
 "c06_r1": "[hurt, quietly] ", "c06_b1": "[guilty, flat] ", "c06_n5": "[sadly] ", "c06_n6": "[building] ",
 "c06_n7": "[amazed] ", "c06_n7b": "[sadly] ", "c06_n8": "[sadly] ", "c06_n9": "[softly] ", "c06_n10": "[softly] ",
 "c06_n10c": "[sadly] ", "c06_n10b": "[sadly] ", "c06_n11": "[softly] ",
 "c07_nw1": "[urgent news anchor] ", "c07_n1": "[tense] ", "c07_n2": "[ominous, quietly] ", "c07_b1": "[shouting, panicked] ",
 "c07_n3": "[intense] ", "c07_n4": "[intense] ", "c07_n5": "[tense] ", "c07_n6": "[shocked] ", "c07_n7": "[tense] ",
 "c07_n8": "[emotional] ", "c07_b2": "[emotional, shaky] ", "c07_d1": "[urgent, warm] ", "c07_n9": "[building] ",
 "c07_d2": "[warm, steady] ", "c07_n10": "[tense] ", "c07_n10b": "[building] ", "c07_n11": "[triumphant] ",
 "c07_r1": "[shouting] ", "c07_n12": "[emotional] ", "c07_n13": "[softly, emotional] ", "c07_n14": "[warmly] ",
 "c08_n1": "[warmly] ", "c08_n2": "[amused] ", "c08_o1": "[cheerful] ", "c08_n2b": "[amused] ", "c08_n3": "[warmly] ",
 "c08_n4": "[warmly] ", "c08_d1": "[teasing, warm] ", "c08_b1": "[laughing softly] ", "c08_n5": "[warmly] ",
 "c08_n6": "[warmly] ",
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
