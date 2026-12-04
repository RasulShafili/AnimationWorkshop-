"""upload package → ~/Desktop/YouTube_uzun_videolar/reaction"""
import os, shutil, re, json
from lines import L
D = "/home/rasul/Desktop/Animations/longform25/reaction"; OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/reaction"; os.makedirs(OUT, exist_ok=True)
G = json.load(open(f"{D}/out/global.json")); TEXT = {i: t for c, i, w, t in L}; LN = {l["id"]: l for l in G["lines"]}
def ts(t): ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
srt = []
for l in G["lines"]:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", TEXT[l["id"]]) if p.strip()]; J = []
    for p in parts: (J.append(p) if not J or len(J[-1]) + len(p) > 78 else J.__setitem__(-1, J[-1] + " " + p))
    n = sum(map(len, J)); a = l["t0"]
    for p in J: b = a + (l["t1"] - l["t0"]) * len(p) / n; srt.append((a, b, p)); a = b
open(f"{OUT}/subtitles_en.srt", "w").write("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{p}\n" for k, (a, b, p) in enumerate(srt, 1)))
CH = [("c01_n1", "The bus with no brakes"), ("c02_n1", "The clumsiest kid in school"), ("c03_n1", "Lightning at the bus stop"), ("c04_n1", "The world slows down"),
      ("c05_n1", "Dodgeball vs Tyler"), ("c06_n1", "160 km/h"), ("c07_n1", "Saving strangers"), ("c08_n1", "Famous overnight"),
      ("c09_n1", "The price"), ("c10_n1", "The Sky Loop"), ("c11_n1", "100x"), ("c12_n1", "Two seconds"), ("c13_n1", "The storm is back")]
chap = []
for k, (lid, name) in enumerate(CH):
    o = 0 if k == 0 else LN[lid]["t0"] - .4; chap.append(f"{int(o // 60)}:{int(o % 60):02d} {name}")
TITLE = "What If Your Reaction Time Was 10x Faster?"
desc = f"""A normal person reacts in a quarter of a second. After a lightning strike, you react in two hundredths. Raindrops hang in the air. Falling plates wait for you. Dodgeballs look like balloons.

But your brain is 10x faster, your body is not. And when a brand-new roller coaster starts to break with your best friend on it, you have exactly one second.

What would YOU do with 10x faster reactions? Tell me in the comments!

Chapters:
""" + "\n".join(chap) + """

Original animated story. All characters, music and sound effects are original.

#whatif #animation #story #superpower #reactiontime"""
open(f"{OUT}/title_and_description.txt", "w").write(f"TITLE:\n{TITLE}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\nwhat if, reaction time, 10x faster, superpower, slow motion, what if animation, animated story, roller coaster, dodgeball, story animation\n")
shutil.copy(f"{D}/out/final.mp4", f"{OUT}/what_if_reaction_10x.mp4")
for v in "AB": shutil.copy(f"{D}/out/thumb_{v}.jpg", f"{OUT}/thumbnail_{v}_1280x720.jpg")
shutil.copy(f"{D}/gemini_thumb_prompt.txt", OUT); shutil.copy(f"{D}/out/cast_sheet.png", OUT)
print("\n".join(chap)); print(OUT)
