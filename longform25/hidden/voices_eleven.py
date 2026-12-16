"""ElevenLabs VO for hidden. python3 voices_eleven.py [ids...] -> vo/eleven/<id>.mp3, vo/<id>.wav (24k float), vo16/<id>.wav (44.1k s16)"""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
from eleven_tts import tts
from lines import L
HERE = Path(__file__).resolve().parent
VID = {"N": "nPczCjzI2devNBz1zQrb",        # Brian (house narrator)
       "MOM": "EXAVITQu4vr4xnSDxMaL",      # Sarah
       "KANE": "cjVigY5qzO86Huf0OWal",     # Eric (smooth villain)
       "NEWS": "onwK4e9ZLuTAKqWW03F9",     # Daniel (broadcaster)
       "COACH": "IKne3meq5aSn9XLyUdCD",    # Charlie
       "BEN": "7KFuQ6QildjS2Dsxi5Fz", "MAYA": "dvnSEVCQ6vDz61zZEfSd", "OMAR": "DcrNEA3xSROuf66LiMhp",
       "ROSIE": "LiBiN3P3jwZbBz8WCrA5", "TYLER": "eLBeGGwPEgvI0vLVC1v3"}  # WIV house voices (Tyler = old Tommy voice)
STAB = {"N": .5}
TAGS = {
 "c01_r1": "[scared, breathless] ", "c01_n1": "[intrigued] ", "c01_n2": "[mysterious] ", "c01_t1": "[mocking, laughing] ",
 "c01_n3": "[quietly, curious] ", "c01_m1": "[scared, whispering] ", "c01_n5": "[ominous] ", "c01_y1": "[determined] ",
 "c01_n6": "[dramatic] ", "c02_r1": "[annoyed] ", "c02_b1": "[fake strained] ", "c02_r2": "[proud] ",
 "c02_n5": "[deadpan] ", "c02_n6": "[warmly] ", "c02_o1": "[concerned] ", "c02_b2": "[fake tired] ", "c02_c1": "[shouting] ",
 "c02_t1": "[cocky, shouting] ", "c03_n3": "[tense] ", "c03_n4": "[intense] ", "c03_r1": "[scared, breathless] ",
 "c03_tv": "[urgent] ", "c03_k1": "[smooth, friendly] ", "c03_n9": "[ominous, quietly] ",
 "c04_y1": "[businesslike] ", "c04_b1": "[surprised] ", "c04_y2": "[cheerful] ", "c04_y3": "[impressed] ", "c04_b2": "[nervous joke] ",
 "c04_n3": "[warmly] ", "c04_o1": "[disgusted, joking] ", "c04_n8": "[tense] ",
 "c05_t1": "[cocky] ", "c05_k1": "[cold, smooth] ", "c05_n4": "[flat] ", "c05_o1": "[hurt, angry] ", "c05_b1": "[quietly] ",
 "c05_n6": "[sadly] ", "c06_m1": "[scared, whispering] ", "c06_b1": "[upset] ", "c06_m2": "[softly, firm] ", "c06_n2": "[quietly] ",
 "c06_n4": "[ominous] ", "c06_n6": "[ominous, slowly] ", "c06_n7": "[sadly] ", "c06_tv": "[excited announcer] ",
 "c07_k1": "[showman, loud] ", "c07_n3": "[urgent] ", "c07_m1": "[emotional, quietly] ", "c07_n6": "[slowly, building] ",
 "c07_n8": "[intense] ", "c07_t1": "[shocked] ", "c07_b1": "[calm, kind] ", "c07_n10": "[amused] ", "c07_k2": "[smug, whispering] ",
 "c07_n12": "[building excitement] ", "c07_n13": "[triumphant] ", "c08_n1": "[warmly, proud] ", "c08_y1": "[teasing, smiling] ",
 "c08_b1": "[shy, smiling] ", "c08_n5": "[warmly, amused] ", "c08_r1": "[annoyed] ", "c08_n7": "[warmly, curious] ",
}
only = set(sys.argv[1:])
narr = [l for l in L if l[2] == "N"]
used = 0
for ch, lid, who, text in L:
    if only and lid not in only: continue
    mp3 = HERE / "vo" / "eleven" / f"{lid}.mp3"
    if mp3.exists() and not only: continue
    prev = nxt = None
    if who == "N":
        j = [x[1] for x in narr].index(lid)
        prev = narr[j - 1][3] if j else None
        nxt = narr[j + 1][3] if j + 1 < len(narr) else None
    used += tts(TAGS.get(lid, "") + text, VID[who], mp3, stability=STAB.get(who, .4), prev=prev, nxt=nxt)
    (HERE / "vo16").mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", "24000", "-c:a", "pcm_f32le", str(HERE / "vo" / f"{lid}.wav")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", "44100", "-c:a", "pcm_s16le", str(HERE / "vo16" / f"{lid}.wav")], check=True)
    print(lid, who, "ok", flush=True)
print("chars", used)
