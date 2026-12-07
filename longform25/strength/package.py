"""upload package → ~/Desktop/YouTube_uzun_videolar/strength"""
import os, shutil, re, json
from lines import L
D = "/home/rasul/Desktop/Animations/longform25/strength"; OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/strength"; os.makedirs(OUT, exist_ok=True)
G = json.load(open(f"{D}/out/global.json")); TEXT = {i: t for c, i, w, t in L}; LN = {l["id"]: l for l in G["lines"]}
def ts(t): ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
srt = []
for l in G["lines"]:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", TEXT[l["id"]]) if p.strip()]; J = []
    for p in parts: (J.append(p) if not J or len(J[-1]) + len(p) > 78 else J.__setitem__(-1, J[-1] + " " + p))
    n = sum(map(len, J)); a = l["t0"]
    for p in J: b = a + (l["t1"] - l["t0"]) * len(p) / n; srt.append((a, b, p)); a = b
open(f"{OUT}/subtitles_en.srt", "w").write("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{p}\n" for k, (a, b, p) in enumerate(srt, 1)))
CH = [("c01_n1", "The dam is cracking"), ("c02_n1", "The birthday wish"), ("c03_n1", "Day 2: too strong for a toothbrush"),
      ("c04_n1", "Day 5: dodgeball through the wall"), ("c05_n1", "Day 7: the car"), ("c06_n1", "Day 10: I can't hug my sister"),
      ("c07_n1", "Day 13: the army arrives"), ("c08_n1", "Day 16: the stuck cargo ship"), ("c09_n1", "Day 20: the desert bunker"),
      ("c10_n1", "Day 25: the earthquake"), ("c11_n1", "Holding the dam"), ("c12_n1", "Day 30: one last wish")]
chap = []
for k, (lid, name) in enumerate(CH):
    o = 0 if k == 0 else LN[lid]["t0"] - .4; chap.append(f"{int(o // 60)}:{int(o % 60):02d} {name}")
TITLE = "What If Your Strength Doubled Every Day?"
desc = ("On your thirteenth birthday you make a wish: to be the strongest kid in the world. At midnight your strength doubles. "
        "And the next midnight it doubles again. Every single night.\n\n"
        "Day one, you open the jar nobody can open. Day five, a dodgeball goes through the gym wall. Day seven, you lift a car off a kid with one hand "
        "and the video goes viral. But by day ten you can't hold a pencil, you can't use a phone, and you can't hug your little sister.\n\n"
        "Then the army arrives. A stuck cargo ship, a sneeze that blows out every window on your street, a desert bunker and a general who wants a weapon. "
        "And on day twenty five, an earthquake cracks the dam above your hometown.\n\n"
        "If your strength doubled every day, what is the first thing you would lift? Tell me in the comments!\n\nChapters:\n" + "\n".join(chap) +
        "\n\nOriginal animated story. All characters, music and sound effects are original.\n\n"
        "#whatif #animation #story #superpower #strength")
TAGS = "what if, what if your strength doubled every day, strength doubles every day, super strength, what if animation, animated story, strongest kid in the world, story animation, what if scenario, superpower story"
open(f"{OUT}/title_and_description.txt", "w").write(f"TITLE:\n{TITLE}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\n{TAGS}\n")
shutil.copy(f"{D}/out/final.mp4", f"{OUT}/what_if_your_strength_doubled_every_day.mp4")
shutil.copy(f"{D}/gemini_thumb_prompt.txt", OUT)
shutil.copy("/home/rasul/Desktop/Animations/refs_watch/THUMBNAIL_STYLE_REF.png", f"{OUT}/style_reference.png")
print("\n".join(chap)); print(OUT)
