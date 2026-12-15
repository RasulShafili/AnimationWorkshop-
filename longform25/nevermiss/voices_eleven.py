"""ElevenLabs VO for nevermiss. Adults now (free credits); kids after Starter (voice design).
python3 voices_eleven.py adults|kids [ids...]  -> vo/eleven/<id>.mp3, vo/<id>.wav (24k float), vo16/<id>.wav (44.1k s16)"""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
from eleven_tts import tts
from lines import L
HERE = Path(__file__).resolve().parent
VID = {"N": "nPczCjzI2devNBz1zQrb",        # Brian (owner pick 2026-12-15)
       "DAD": "iP95p4xoKVk53GoZ742B",      # Chris
       "MOM": "EXAVITQu4vr4xnSDxMaL",      # Sarah
       "CRANE": "N2lVS1w4EtoT3dr4eOWO",    # Callum
       "ANNOUNCER": "IKne3meq5aSn9XLyUdCD",  # Charlie
       "BEN": "7KFuQ6QildjS2Dsxi5Fz",       # WIV Ben (designed, owner pick BEN_2)
       "MAYA": "dvnSEVCQ6vDz61zZEfSd",      # WIV Maya (designed, owner pick MAYA_1)
       "OMAR": "DcrNEA3xSROuf66LiMhp", "ROSIE": "LiBiN3P3jwZbBz8WCrA5", "TOMMY": "eLBeGGwPEgvI0vLVC1v3"}  # WIV Omar/Rosie/Tommy (OMAR_3, ROSIE_1, TOMMY_1)
STAB = {"N": .5}
KIDS = {"BEN", "OMAR", "ROSIE", "MAYA", "TOMMY"}
TAGS = {  # v4 audio tags (not spoken) — delivery per line
 "c01_n3": "[quietly] ", "c01_c1": "[shouting] ", "c03_n4": "[deadpan] ", "c03_n4c": "[warmly] ",
 "c04_c1": "[smooth, smug] ", "c04_d1": "[emotional, quietly] ", "c05_c1": "[smug] ",
 "c05_n4": "[flat] ", "c06_n1": "[softly] ", "c06_m1": "[upset, whispering] ", "c06_n6": "[sadly] ",
 "c07_n1": "[quietly] ", "c07_n5": "[softly] ", "c08_a1": "[shouting, excited] ", "c08_n4": "[urgent] ",
 "c08_n6": "[tense] ", "c08_n10": "[building excitement] ", "c08_n12": "[laughing softly] ",
 "c03_b2": "[unsure] ", "c03_y1": "[teasing] ", "c06_b1": "[cold, cruel] ", "c06_y1": "[hurt, quietly] ",
 "c08_b1": "[determined] ", "c08_y1": "[shy, breathless, smiling] ",
 "c02_r1": "[proud, shy] ", "c02_r2": "[excited, shouting] ", "c03_o2": "[firm, calm] ",
 "c05_t1": "[crying, quietly] ", "c06_o1": "[angry, shouting] ", "c07_o1": "[flat, cold] ", "c08_o1": "[shouting] ",
 "c09_c1": "[cold] ", "c09_d1": "[firm, proud] ", "c09_n5": "[warmly, amused] ", "c09_n6": "[warmly] ",
}
mode = sys.argv[1]; only = set(sys.argv[2:])
narr = [l for l in L if l[2] == "N"]
used = 0
for k, (ch, lid, who, text) in enumerate(L):
    if only and lid not in only: continue
    if (mode == "adults") == (who in KIDS): continue
    prev = nxt = None
    if who == "N":
        j = [x[1] for x in narr].index(lid)
        prev = narr[j - 1][3] if j else None
        nxt = narr[j + 1][3] if j + 1 < len(narr) else None
    mp3 = HERE / "vo" / "eleven" / f"{lid}.mp3"
    used += tts(TAGS.get(lid, "") + text, VID[who], mp3, stability=STAB.get(who, .4), prev=prev, nxt=nxt)
    (HERE / "vo16").mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", "24000", "-c:a", "pcm_f32le", str(HERE / "vo" / f"{lid}.wav")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", "44100", "-c:a", "pcm_s16le", str(HERE / "vo16" / f"{lid}.wav")], check=True)
    print(lid, who, "ok", flush=True)
print("chars", used)
