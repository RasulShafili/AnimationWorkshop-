"""upload package → ~/Desktop/YouTube_uzun_videolar/seeiq"""
import os, shutil, re, json
from lines import L
D = "/home/rasul/Desktop/Animations/longform25/timecoin"; OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/seeiq"; os.makedirs(OUT, exist_ok=True)
G = json.load(open(f"{D}/out/global.json")); TEXT = {i: t for c, i, w, t in L}; LN = {l["id"]: l for l in G["lines"]}
def ts(t): ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
srt = []
for l in G["lines"]:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", TEXT[l["id"]]) if p.strip()]; J = []
    for p in parts: (J.append(p) if not J or len(J[-1]) + len(p) > 78 else J.__setitem__(-1, J[-1] + " " + p))
    n = sum(map(len, J)); a = l["t0"]
    for p in J: b = a + (l["t1"] - l["t0"]) * len(p) / n; srt.append((a, b, p)); a = b
open(f"{OUT}/subtitles_en.srt", "w").write("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{p}\n" for k, (a, b, p) in enumerate(srt, 1)))
CH = [("c01_n1", "A world of numbers"), ("c02_n1", "The brain scanner explodes"), ("c03_n1", "Everyone has a number... except me"),
      ("c04_n1", "The fake genius and the quiet 181"), ("c05_n1", "Sir Beeps wins the robot contest"), ("c06_n1", "The city goes black"),
      ("c07_n1", "The man in white"), ("c08_n1", "ScoreGlasses change the world"), ("c09_n1", "The numbers can move"),
      ("c10_n1", "World Score Day, live"), ("c11_n1", "Your number isn't finished")]
chap = []
for k, (lid, name) in enumerate(CH):
    o = 0 if k == 0 else LN[lid]["t0"] - .4; chap.append(f"{int(o // 60)}:{int(o % 60):02d} {name}")
TITLE = "What If You Could See Everyone's IQ?"
desc = ("One day a broken brain scanner blows up on your head, and the next morning you see a glowing number above every head. "
        "Your dad: 98. Your little sister: 140. The goldfish: 2. The class \"genius\": a red 72. The quiet girl nobody talks to: 181. Your own number? Just a question mark.\n\n"
        "Then a billionaire steals the power from your brain and sells it to two billion people as ScoreGlasses. Companies hire only greens, schools split classes by colour, "
        "and on World Score Day everyone's number gets locked forever. But you found out the one thing he's hiding: the numbers can MOVE.\n\n"
        "What do you think your number would be? Tell me in the comments!\n\nChapters:\n" + "\n".join(chap) +
        "\n\nOriginal animated story. All characters, music and sound effects are original. IQ is not destiny: the brain keeps changing as you learn.\n\n"
        "#whatif #animation #story #iq #superpower")
TAGS = "what if, what if you could see everyone's iq, iq, see iq, iq test, superpower, what if animation, animated story, smart vs dumb, genius, story animation"
open(f"{OUT}/title_and_description.txt", "w").write(f"TITLE:\n{TITLE}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\n{TAGS}\n")
shutil.copy(f"{D}/out/final.mp4", f"{OUT}/what_if_you_could_see_everyones_iq.mp4")
shutil.copy(f"{D}/gemini_thumb_prompt.txt", OUT)
shutil.copy("/home/rasul/Desktop/Animations/refs_watch/THUMBNAIL_STYLE_REF.png", f"{OUT}/style_reference.png")
print("\n".join(chap)); print(OUT)
