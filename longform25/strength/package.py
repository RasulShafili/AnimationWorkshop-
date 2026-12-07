"""upload package → ~/Desktop/YouTube_uzun_videolar/asleep"""
import os, shutil, re, json
from lines import L
D = "/home/rasul/Desktop/Animations/longform25/strength"; OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/asleep"; os.makedirs(OUT, exist_ok=True)
G = json.load(open(f"{D}/out/global.json")); TEXT = {i: t for c, i, w, t in L}; LN = {l["id"]: l for l in G["lines"]}
def ts(t): ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
srt = []
for l in G["lines"]:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", TEXT[l["id"]]) if p.strip()]; J = []
    for p in parts: (J.append(p) if not J or len(J[-1]) + len(p) > 78 else J.__setitem__(-1, J[-1] + " " + p))
    n = sum(map(len, J)); a = l["t0"]
    for p in J: b = a + (l["t1"] - l["t0"]) * len(p) / n; srt.append((a, b, p)); a = b
open(f"{OUT}/subtitles_en.srt", "w").write("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{p}\n" for k, (a, b, p) in enumerate(srt, 1)))
CH = [("c01_n1", "Eight billion people asleep"), ("c02_n1", "7:02 PM: the hum"), ("c03_n1", "The whole street is asleep"),
      ("c04_n1", "The best night of my life"), ("c05_n1", "Dad is on a plane"), ("c06_n1", "A car is moving"),
      ("c07_n1", "Nora"), ("c08_n1", "The fire truck"), ("c09_n1", "The tower and the lion"),
      ("c10_n1", "Nora alone"), ("c11_n1", "Eight billion phones"), ("c12_n1", "Test one complete")]
chap = []
for k, (lid, name) in enumerate(CH):
    o = 0 if k == 0 else LN[lid]["t0"] - .4; chap.append(f"{int(o // 60)}:{int(o % 60):02d} {name}")
TITLE = "What If Everyone Fell Asleep Except You?"
desc = ("At 7:02 PM a strange hum goes around the planet, and eight billion people fall asleep at the same second. Taxi drivers at green lights. "
        "A chef face-down in a cake. Ninety thousand football fans in the stands. Everyone... except you, because you had your headphones on.\n\n"
        "For one hour it's the best night of your life: the highway is yours, the ice cream shop is yours, the toy store is yours. "
        "Then the news map shows nine thousand planes in the air with every pilot asleep. And one of them is your dad's.\n\n"
        "A stolen armored truck, a girl who can feel sound, a fire truck nobody can drive, a hungry lion and a giant grey tower with red lights. "
        "You have less than two hours of fuel to wake up the whole world.\n\n"
        "If the whole world fell asleep and only you were awake, what would you do first? Tell me in the comments!\n\nChapters:\n" + "\n".join(chap) +
        "\n\nOriginal animated story. All characters, music and sound effects are original.\n\n"
        "#whatif #animation #story #asleep #headphones")
TAGS = "what if, what if everyone fell asleep, everyone fell asleep except you, only one awake, what if animation, animated story, last person awake, story animation, what if scenario, world asleep"
open(f"{OUT}/title_and_description.txt", "w").write(f"TITLE:\n{TITLE}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\n{TAGS}\n")
shutil.copy(f"{D}/out/final.mp4", f"{OUT}/what_if_everyone_fell_asleep_except_you.mp4")
shutil.copy(f"{D}/gemini_thumb_prompt.txt", OUT)
shutil.copy("/home/rasul/Desktop/Animations/refs_watch/THUMBNAIL_STYLE_REF.png", f"{OUT}/style_reference.png")
print("\n".join(chap)); print(OUT)
