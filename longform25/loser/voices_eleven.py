"""ElevenLabs VO for loser. python3 voices_eleven.py [ids...] -> vo/eleven/<id>.mp3, vo/<id>.wav (24k float), vo16/<id>.wav (44.1k s16)
Owner 2026-12-20: narrator = ERIC (the 2nd sample from nevermiss/eleven_samples, N_eric) — Miko-style 2nd-person narration.
House WIV voices for BEN/ROSIE/OMAR/MAYA, MOM Sarah, DAD Chris, NEWS Daniel (male anchor). New: GRANNY PIM = Nana Margaret,
KRUSHER = Harry (fierce warrior), LILY = Jessica pitched up x1.18 (child voices are blocked; teen/young + pitch).
Each line ONCE; without ids only missing mp3s are generated. Log -> vo_log.txt."""
import sys, subprocess, time
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
from eleven_tts import tts
from lines import L
HERE = Path(__file__).resolve().parent
VID = {"N": "cjVigY5qzO86Huf0OWal",        # Eric (owner's pick 2026-12-20)
       "MOM": "EXAVITQu4vr4xnSDxMaL", "DAD": "iP95p4xoKVk53GoZ742B", "NEWS": "onwK4e9ZLuTAKqWW03F9",
       "GRANNY PIM": "xIzR6egd3S3LJZbVW0c1", "KRUSHER": "SOYHLrjzK2X1ezoPC6cr", "LILY": "cgSgspJ2msm6clMCkdW9",
       "BEN": "7KFuQ6QildjS2Dsxi5Fz", "MAYA": "dvnSEVCQ6vDz61zZEfSd", "OMAR": "DcrNEA3xSROuf66LiMhp",
       "ROSIE": "LiBiN3P3jwZbBz8WCrA5"}
STAB = {"N": .5, "GRANNY PIM": .5, "DAD": .5}
PITCH = {"LILY": 1.18}
TAGS = {
 "c01_n1": "[intense, low] ", "c01_n2": "[quietly] ", "c01_n3": "[calm, warm] ", "c01_n4": "[matter-of-fact] ",
 "c01_n5": "[serious] ", "c01_n6": "[amused] ",
 "c02_l1": "[excited, giggling] ", "c02_n1": "[amused] ", "c02_n2": "[deadpan] ", "c02_n3": "[deadpan] ", "c02_o1": "[teasing] ",
 "c02_n4": "[warmly] ", "c02_n5": "[softly] ", "c02_m1": "[gently] ", "c02_n6": "[warmly, amused] ", "c02_n7": "[curious] ",
 "c02_n8": "[deadpan] ", "c02_n9": "[deadpan] ", "c02_r1": "[shouting] ", "c02_n10": "[amused] ", "c02_r2": "[curious, sly] ",
 "c02_n11": "[amused] ", "c02_d1": "[panicked] ", "c02_n12": "[intrigued] ",
 "c03_n1": "[excited] ", "c03_n2": "[amused] ", "c03_n3": "[amused] ", "c03_n4": "[warmly] ", "c03_n5": "[amused] ",
 "c03_b1": "[fake dramatic] ", "c03_n6": "[deadpan] ", "c03_n7": "[amused] ", "c03_n8": "[amused] ", "c03_y1": "[excited] ",
 "c03_n9": "[cheerful] ", "c03_n10": "[mysterious] ",
 "c04_n1": "[curious] ", "c04_p1": "[calm, knowing] ", "c04_b1": "[confused] ", "c04_n2": "[awed] ", "c04_n3": "[amazed] ",
 "c04_p2": "[dry, amused] ", "c04_n4": "[awed] ", "c04_p3": "[calm, wise] ", "c04_b2": "[cocky] ", "c04_n5": "[amused] ",
 "c04_n6": "[tense] ", "c04_n7": "[tense] ", "c04_n8": "[sadly] ", "c04_n9": "[ominous] ",
 "c05_n1": "[building] ", "c05_n2": "[tense] ", "c05_o1": "[encouraging] ", "c05_n3": "[tense, quietly] ", "c05_n4": "[sadly] ",
 "c05_n5": "[sadly] ", "c05_o2": "[hurt, quietly] ", "c05_b1": "[defensive] ", "c05_o3": "[hurt] ", "c05_n6": "[sadly] ",
 "c05_n7": "[sadly, quietly] ",
 "c06_n1": "[deadpan] ", "c06_n2": "[softly] ", "c06_n3": "[amused, warm] ", "c06_d1": "[kind, patient] ", "c06_n4": "[softly] ",
 "c06_n5": "[tense, quietly] ", "c06_r1": "[hurt, quietly] ", "c06_b1": "[sad, quietly] ", "c06_n6": "[sadly] ", "c06_n7": "[softly] ",
 "c06_n8": "[softly] ", "c06_p1": "[gentle] ", "c06_n9": "[amused] ", "c06_n10": "[warmly] ", "c06_n11": "[softly, amazed] ",
 "c06_p2": "[warm, proud] ", "c06_n12": "[ominous] ",
 "c07_nw1": "[excited news anchor] ", "c07_n1": "[building] ", "c07_n2": "[serious] ", "c07_n3": "[intense, low] ",
 "c07_n4": "[tense] ", "c07_n5": "[urgent] ", "c07_b2": "[shouting, panicked] ", "c07_n6": "[intense] ", "c07_n7": "[tense] ",
 "c07_n8": "[emotional] ", "c07_o1": "[shouting] ", "c07_n9": "[building, emotional] ", "c07_k1": "[mocking, gruff] ",
 "c07_n10": "[softly] ", "c07_b3": "[calm, firm] ", "c07_n11": "[calm] ", "c07_n12": "[emotional] ", "c07_n13": "[warmly] ",
 "c08_n1": "[warmly] ", "c08_n2": "[amused, warm] ", "c08_n3": "[warmly] ", "c08_n4": "[amused] ", "c08_l1": "[excited] ",
 "c08_n5": "[warmly] ", "c08_n6": "[softly, playful] ", "c08_n7": "[warmly] ",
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
