"""upload package → ~/Desktop/YouTube_uzun_videolar/shift"""
import os, shutil, re, json
from lines import L
D = "/home/rasul/Desktop/Animations/longform25/shift"; OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/shift"; os.makedirs(OUT, exist_ok=True)
G = json.load(open(f"{D}/out/global.json")); TEXT = {i: t for c, i, w, t in L}; LN = {l["id"]: l for l in G["lines"]}
def ts(t): ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
srt = []
for l in G["lines"]:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", TEXT[l["id"]]) if p.strip()]; J = []
    for p in parts: (J.append(p) if not J or len(J[-1]) + len(p) > 78 else J.__setitem__(-1, J[-1] + " " + p))
    n = sum(map(len, J)); a = l["t0"]
    for p in J: b = a + (l["t1"] - l["t0"]) * len(p) / n; srt.append((a, b, p)); a = b
open(f"{OUT}/subtitles_en.srt", "w").write("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{p}\n" for k, (a, b, p) in enumerate(srt, 1)))
CH = [("c01_n1", "The runaway bus"), ("c02_n1", "Mimic the 200-year-old chameleon"), ("c03_n1", "Cat, dog, parrot... lamp"), ("c04_n1", "Tank and the skunk"),
      ("c05_maya1", "Maya finds out"), ("c06_n1", "The Shifter is born"), ("c07_n1", "The factory trap"), ("c08_n1", "Six hours as an eagle"),
      ("c09_n1", "Wanted: Finn"), ("c10_n1", "The duel in the forest"), ("c11_lily2", "Fire against rain"), ("c12_n1", "Come back, Finn"), ("c13_n1", "Home"), ("c14_n1", "Uh-oh")]
chap = []
for k, (lid, name) in enumerate(CH):
    o = 0 if k == 0 else LN[lid]["t0"] - .4; chap.append(f"{int(o // 60)}:{int(o % 60):02d} {name}")
TITLE = "What If You Could Shapeshift Into Anything?"
desc = ("A 200-year-old chameleon licks your finger at the zoo. That night you turn into a cat. Then a dog, a parrot, a goldfish (bad idea) and a lamp.\n\n"
        "Soon you stop a runaway bus as an elephant, carry a family out of a fire as a condor and push a cruise ship off the rocks as a blue whale. "
        "But stay in one shape too long and you start to forget who you are. And someone else wants the chameleon's power...\n\n"
        "What would YOU turn into first? Tell me in the comments!\n\nChapters:\n" + "\n".join(chap) +
        "\n\nOriginal animated story. All characters, music and sound effects are original.\n\n#whatif #animation #story #superpower #shapeshift")
TAGS = "what if, shapeshift, shapeshifter, turn into any animal, superpower, what if animation, animated story, chameleon, story animation, kids hero"
open(f"{OUT}/title_and_description.txt", "w").write(f"TITLE:\n{TITLE}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\n{TAGS}\n")
shutil.copy(f"{D}/out/final.mp4", f"{OUT}/what_if_you_could_shapeshift.mp4")
for n in ("bus", "fire", "fake"):
    if os.path.exists(f"{D}/out/teaser_{n}.mp4"): shutil.copy(f"{D}/out/teaser_{n}.mp4", f"{OUT}/teaser_{n}_1080x1920.mp4")
for v in "AB": shutil.copy(f"{D}/out/thumb_{v}.jpg", f"{OUT}/thumbnail_{v}_1280x720.jpg")
shutil.copy(f"{D}/gemini_thumb_prompt.txt", OUT)
print("\n".join(chap)); print(OUT)
