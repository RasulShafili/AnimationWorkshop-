"""upload package → ~/Desktop/YouTube_uzun_videolar/grandma"""
import os, shutil, re, json
from lines import L
D = "/home/rasul/Desktop/Animations/longform25/invisible"; OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/grandma"; os.makedirs(OUT, exist_ok=True)
G = json.load(open(f"{D}/out/global.json")); TEXT = {i: t for c, i, w, t in L}; LN = {l["id"]: l for l in G["lines"]}
def ts(t): ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
srt = []
for l in G["lines"]:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", TEXT[l["id"]]) if p.strip()]; J = []
    for p in parts: (J.append(p) if not J or len(J[-1]) + len(p) > 78 else J.__setitem__(-1, J[-1] + " " + p))
    n = sum(map(len, J)); a = l["t0"]
    for p in J: b = a + (l["t1"] - l["t0"]) * len(p) / n; srt.append((a, b, p)); a = b
open(f"{OUT}/subtitles_en.srt", "w").write("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{p}\n" for k, (a, b, p) in enumerate(srt, 1)))
CH = [("c01_n1", "Grandma is in my class"), ("c02_n1", "The 74th birthday wish"), ("c03_n1", "Brand new knees"),
      ("c04_n1", "Granny Twelve goes viral"), ("c05_n1", "Mr. Pell"), ("c06_n1", "The million dollar show"),
      ("c07_n1", "The door frame"), ("c08_n1", "The blue scarf"), ("c09_n1", "Live at the stadium"), ("c10_n1", "Old again")]
chap = []
for k, (lid, name) in enumerate(CH):
    o = 0 if k == 0 else LN[lid]["t0"] - .4; chap.append(f"{int(o // 60)}:{int(o % 60):02d} {name}")
TITLE = "What If Your Grandma Woke Up 12 Years Old?"
desc = ("On her seventy fourth birthday, Grandma June blows out her candles and makes a wish. The next morning she is twelve years old. "
        "Same memories. Same opinions. Brand new knees. And now she is in your seventh grade class.\n\n"
        "At first it's amazing. She beats the bus, hears the mosquito ringtone nobody over 25 can hear, and goes viral as Granny Twelve. "
        "You become her manager, sell selfies and Youth Candles, and the shoebox under your bed fills up with money. "
        "Then the pencil lines on the kitchen door frame start going down. Every Sunday at midnight, Grandma loses one more year.\n\n"
        "Forty thousand people in a stadium, a giant clock counting down to midnight, and one last candle from her birthday cake.\n\n"
        "Would you want your grandma to be twelve years old? Tell me in the comments!\n\nChapters:\n" + "\n".join(chap) +
        "\n\nFacts in the story: the oldest person ever recorded, Jeanne Calment, lived to 122. Children grow about 5-6 cm a year. "
        "The 'mosquito' ringtone (around 17 kHz) is too high for most adults to hear. About 600 million people watched the Apollo 11 Moon landing live.\n\n"
        "Original animated story. All characters, music and sound effects are original.\n\n"
        "#whatif #animation #story #grandma #family")
TAGS = "what if, what if your grandma woke up 12 years old, grandma turns into a kid, what if animation, animated story, family story, grandma story, story animation, what if scenario, emotional animation"
open(f"{OUT}/title_and_description.txt", "w").write(f"TITLE:\n{TITLE}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\n{TAGS}\n")
shutil.copy(f"{D}/out/final.mp4", f"{OUT}/what_if_your_grandma_woke_up_12_years_old.mp4")
shutil.copy(f"{D}/gemini_thumb_prompt.txt", OUT)
shutil.copy("/home/rasul/Desktop/Animations/refs_watch/THUMBNAIL_STYLE_REF.png", f"{OUT}/style_reference.png")
print("\n".join(chap)); print(OUT)
