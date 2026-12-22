"""ElevenLabs VO for rankzero (owner OK 2026-12-22). python3 voices_eleven.py [ids...] -> vo/eleven/<id>.mp3, vo/<id>.wav, vo16/<id>.wav
Narrator = ERIC. House voices BEN/ROSIE/OMAR; BLAZE = Liam (young, confident); VALE = Alice (clear, British).
Dialogue is generated first: the house voices live only on ElevenLabs account 1. Without ids only missing mp3s are made."""
import sys, subprocess, time
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
from eleven_tts import tts
from lines import L
HERE = Path(__file__).resolve().parent
VID = {"N": "cjVigY5qzO86Huf0OWal", "BEN": "7KFuQ6QildjS2Dsxi5Fz", "OMAR": "DcrNEA3xSROuf66LiMhp", "ROSIE": "LiBiN3P3jwZbBz8WCrA5",
       "BLAZE": "TX3LPaxmHKxFdv7VOQHJ", "VALE": "Xb7hH8MSUJpSbSDYk0k2"}
STAB = {"N": .5}
PITCH = {}
TAGS = {k: f"[{v}] " for k, v in {
 "c01_n1": "intense, low", "c01_n2": "calm, mysterious", "c01_n3": "tense", "c01_n5": "deadpan", "c01_n6": "serious, quietly", "c01_n7": "amused",
 "c02_n1": "bright, amused", "c02_n2": "matter-of-fact", "c02_n3": "deadpan", "c02_bz1": "mocking", "c02_n4": "quietly", "c02_n5": "building",
 "c02_n6": "softly", "c02_n7": "warmly", "c02_o1": "proud, whispering", "c02_n10": "warm, proud", "c02_r1": "curious, thoughtful", "c02_b1": "quick, nervous",
 "c02_r2": "firm", "c02_n11": "softly, sad", "c02_n12": "very softly", "c02_n13": "ominous",
 "c03_n0a": "amused", "c03_n0b": "warmly", "c03_n1": "excited", "c03_n2": "amused", "c03_o1": "shouting, panicked", "c03_n3": "amused",
 "c03_n4": "deadpan", "c03_o2": "shouting, panicked", "c03_n5": "amused", "c03_n6": "excited, amused", "c03_n7": "warm, proud", "c03_n8": "tense",
 "c03_n9": "ominous", "c03_v1": "cold, precise", "c03_n10": "whispering, tense",
 "c04_n1": "building", "c04_n2": "matter-of-fact", "c04_n3": "tense", "c04_n4": "deadpan", "c04_n5": "quietly", "c04_n6": "sadly", "c04_n7": "ominous",
 "c04_n8": "guilty, quietly", "c04_n9": "ominous",
 "c05_n1": "tense", "c05_n2": "deadpan", "c05_v1": "suspicious, slow", "c05_n3": "sadly", "c05_o1": "hurt, quietly", "c05_b1": "ashamed, quietly",
 "c05_o2": "disappointed, calm", "c05_n4": "tense, quietly", "c05_r1": "shocked, hurt, quietly", "c05_n5": "quietly", "c05_n6": "sadly", "c05_n7": "ominous",
 "c06_n1": "tense", "c06_r1": "loud, brave", "c06_n2": "quietly", "c06_n3": "building", "c06_n4": "cold, matter-of-fact", "c06_b1": "angry, cruel",
 "c06_n5": "regretful", "c06_n6": "very softly", "c06_r2": "hurt, gentle", "c06_n7": "sadly", "c06_n8": "softly, warm", "c06_n9": "bright, then sad",
 "c06_n10": "deadpan, sad", "c06_n11": "ominous",
 "c07_n1": "intense", "c07_n2": "urgent, informative", "c07_n3": "urgent", "c07_n4": "determined", "c07_n5": "intense, low", "c07_n6": "tense",
 "c07_r1": "urgent, pleading", "c07_n7": "softly", "c07_b1": "calm, quiet, decided", "c07_n8": "building, fast", "c07_n9": "intense, amazed",
 "c07_n10": "triumphant", "c07_n11": "excited, then alarmed", "c07_n12": "amused, building", "c07_o1": "shouting, triumphant", "c07_n13": "deadpan",
 "c07_bz1": "stunned, out of breath", "c07_b2": "awkward, friendly", "c07_n14": "softly, amused",
 "c08_n1": "warm, proud", "c08_n2": "amused", "c08_n3": "warmly", "c08_n4": "softly", "c08_n5": "warm, building", "c08_r1": "laughing, teasing",
 "c08_n6": "warm, emotional", "c08_n7": "warm, thoughtful"}.items()}
SAY = {"c07_r1": "Ben! Let me carry you."}      # spoken text where the script spelling was misread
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
