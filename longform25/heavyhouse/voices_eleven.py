"""ElevenLabs VO for heavyhouse. python3 voices_eleven.py [ids...] -> vo/eleven/<id>.mp3, vo/<id>.wav (24k float), vo16/<id>.wav (44.1k s16)"""
import sys, subprocess
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
from eleven_tts import tts
from lines import L
HERE = Path(__file__).resolve().parent
VID = {"N": "nPczCjzI2devNBz1zQrb",        # Brian (house narrator)
       "MOM": "EXAVITQu4vr4xnSDxMaL",      # Sarah
       "DAD": "iP95p4xoKVk53GoZ742B",      # Chris
       "GRANDPA": "pqHfZKP75CvOlQylNhV4",  # Bill (old, wise)
       "PARK": "CwhRBWXzGAHq8TQ4Fs17",     # Roger
       "VOSS": "Xb7hH8MSUJpSbSDYk0k2",     # Alice (British, professional)
       "NEWS": "onwK4e9ZLuTAKqWW03F9",     # Daniel
       "COACH": "IKne3meq5aSn9XLyUdCD",    # Charlie
       "BEN": "7KFuQ6QildjS2Dsxi5Fz", "MAYA": "dvnSEVCQ6vDz61zZEfSd", "OMAR": "DcrNEA3xSROuf66LiMhp",
       "ROSIE": "LiBiN3P3jwZbBz8WCrA5"}
STAB = {"N": .5, "GRANDPA": .55}
TAGS = {
 "c01_r1": "[whining, annoyed] ", "c01_m1": "[calm, unbothered] ", "c01_n2": "[mysterious] ", "c01_n3": "[intrigued] ",
 "c01_n1": "[amused] ", "c01_n4": "[curious] ", "c01_n5": "[ominous, quietly] ", "c01_n6": "[dramatic] ",
 "c02_n2": "[amused] ", "c02_r1": "[annoyed, warning] ", "c02_n5": "[deadpan] ", "c02_d1": "[tired dad] ", "c02_n6": "[warmly] ",
 "c02_m1": "[teasing] ", "c02_n7": "[softly] ", "c02_n8": "[sadly, softly] ", "c02_o1": "[deadpan] ",
 "c03_n3": "[amused] ", "c03_c1": "[shouting, furious] ", "c03_o1": "[amazed] ", "c03_b1": "[nervous lie] ",
 "c03_n5": "[curious] ", "c03_n6": "[amused] ", "c03_y1": "[amazed, breathless] ", "c03_b2": "[nervous, too fast] ",
 "c03_n7": "[warmly, amused] ", "c03_y2": "[confused, straining] ", "c03_n11": "[deadpan] ", "c03_y3": "[out of breath, laughing] ",
 "c03_n12": "[warmly] ", "c03_y4": "[cheerful, teasing] ",
 "c04_n1": "[quietly, tense] ", "c04_n2": "[softly] ", "c04_n3": "[tense] ", "c04_n4": "[tense, slowly] ", "c04_n5": "[guilty, quietly] ",
 "c04_p1": "[shocked, shouting] ", "c05_n1": "[serious] ", "c05_n2": "[awed, quietly] ", "c05_d1": "[serious, quietly] ",
 "c05_d2": "[suspicious] ", "c05_b1": "[nervous lie] ", "c05_n3": "[guilty] ", "c05_n4": "[ominous] ", "c05_y1": "[scared] ",
 "c05_b2": "[weak joke] ", "c05_n6": "[sadly] ", "c05_tv": "[urgent] ", "c05_v1": "[commanding, urgent] ", "c05_n8": "[sadly] ",
 "c05_r1": "[angry, crying] ", "c05_n9": "[quietly] ",
 "c06_n1": "[quietly] ", "c06_b1": "[crying, ashamed] ", "c06_d1": "[hurt, quietly] ", "c06_n2": "[sadly, slowly] ",
 "c06_n3": "[sadly] ", "c06_n3b": "[sadly, softly] ", "c06_n4": "[ominous] ", "c06_v1": "[grave, urgent] ", "c06_n5": "[deadpan] ",
 "c06_tv": "[excited announcer] ", "c06_n7": "[slowly, building] ",
 "c07_n1": "[determined] ", "c07_v2": "[shouting] ", "c07_n2": "[emotional, building] ", "c07_d1": "[warm, determined] ",
 "c07_n3": "[building] ", "c07_n4": "[tense] ", "c07_n5": "[intense] ", "c07_d2": "[straining, firm] ", "c07_n6": "[emotional] ",
 "c07_b1": "[crying] ", "c07_d3": "[straining, kind] ", "c07_n7": "[tense, quietly] ", "c07_g1": "[warm, gentle, old] ",
 "c07_n8": "[emotional] ", "c07_g2": "[warm, sad, old] ", "c07_g3": "[warm, gentle, old] ", "c07_n9": "[intense] ",
 "c07_n10": "[emotional, building] ", "c07_r1": "[straining, smiling] ", "c07_b2": "[softly, crying] ", "c07_n11": "[triumphant, slowly] ",
 "c07_n12": "[joyful] ", "c08_n1": "[warmly] ", "c08_n2b": "[amused] ", "c08_n4": "[amused] ", "c08_o1": "[cheerful] ",
 "c08_n5": "[warmly, amused] ", "c08_n6": "[softly, proud] ", "c08_n7": "[warmly, amused] ", "c08_m1": "[surprised, delighted] ",
 "c08_n8": "[warmly, curious] ",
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
