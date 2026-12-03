"""upload package → ~/Desktop/YouTube_uzun_videolar/frozen"""
import os, shutil, re, json
from lines import L
D = "/home/rasul/Desktop/Animations/longform25/frozen"; OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/frozen"; os.makedirs(OUT, exist_ok=True)
G = json.load(open(f"{D}/out/global.json")); TEXT = {i: t for c, i, w, t in L}; LN = {l["id"]: l for l in G["lines"]}
def ts(t): ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
srt = []
for l in G["lines"]:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", TEXT[l["id"]]) if p.strip()]; J = []
    for p in parts: (J.append(p) if not J or len(J[-1]) + len(p) > 78 else J.__setitem__(-1, J[-1] + " " + p))
    n = sum(map(len, J)); a = l["t0"]
    for p in J: b = a + (l["t1"] - l["t0"]) * len(p) / n; srt.append((a, b, p)); a = b
open(f"{OUT}/subtitles_en.srt", "w").write("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{p}\n" for k, (a, b, p) in enumerate(srt, 1)))
CH =CH = [("c01_n1", "Year 3026"), ("c02_n1", "The kid who was always late"), ("c03_n1", "Pod seven"), ("c04_n1", "One thousand years"), ("c05_n1", "Waking up"),
      ("c06_n1", "The future"), ("c07_n1", "No plants on Earth"), ("c08_n1", "Chronos"), ("c09_n1", "The chase"), ("c10_n1", "Mia's message"),
      ("c11_n1", "Planting"), ("c12_n1", "One year later")]
chap = []
for k, (lid, name) in enumerate(CH):
    o = 0 if k == 0 else LN[lid]["t0"] - .4; chap.append(f"{int(o // 60)}:{int(o % 60):02d} {name}")
TITLE = "What If You Were Frozen for 1,000 Years?"
desc = f"""You fall into a test pod in your mom's lab. The glass slams shut. When it opens again, it is the year 3026.

Flying trains, a city on the moon, burgers printed in four seconds, a fidget spinner with its own guard... and not one living plant on the whole planet. The only real seeds left are in the jar your little sister gave you for her science fair.

Would you go back to your family, or stay and save the future? Tell me in the comments!

Chapters:
""" + "\n".join(chap) + """

Original animated story. All characters, music and sound effects are original.

#whatif #frozen #future #animation #story"""
open(f"{OUT}/title_and_description.txt", "w").write(f"TITLE:\n{TITLE}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\nwhat if, frozen for 1000 years, year 3026, future, time travel, what if animation, animated story, cryo sleep, future city, sci-fi story\n")
shutil.copy(f"{D}/out/final.mp4", f"{OUT}/what_if_frozen_1000_years.mp4")
for v in "AB": shutil.copy(f"{D}/out/thumb_{v}.jpg", f"{OUT}/thumbnail_{v}_1280x720.jpg")
shutil.copy(f"{D}/gemini_thumb_prompt.txt", OUT)
print("\n".join(chap)); print(OUT)
