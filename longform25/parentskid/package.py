"""upload package → ~/Desktop/YouTube_uzun_videolar/parentskid"""
import os, shutil, re, json
from lines import L
D = "/home/rasul/Desktop/Animations/longform25/parentskid"; OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/parentskid"; os.makedirs(OUT, exist_ok=True)
G = json.load(open(f"{D}/out/global.json")); TEXT = {i: t for c, i, w, t in L}; LN = {l["id"]: l for l in G["lines"]}
def ts(t): ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
srt = []
for l in G["lines"]:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", TEXT[l["id"]]) if p.strip()]; J = []
    for p in parts: (J.append(p) if not J or len(J[-1]) + len(p) > 78 else J.__setitem__(-1, J[-1] + " " + p))
    n = sum(map(len, J)); a = l["t0"]
    for p in J: b = a + (l["t1"] - l["t0"]) * len(p) / n; srt.append((a, b, p)); a = b
open(f"{OUT}/subtitles_en.srt", "w").write("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{p}\n" for k, (a, b, p) in enumerate(srt, 1)))
CH = [("c01_n1", "1996: the night the dam broke"), ("c02_n1", "My boring dad"), ("c03_n1", "The time capsule tape"), ("c04_n1", "Waking up in 1996"),
      ("c05_n1", "My parents' classmate"), ("c06_n1", "The quarry jump"), ("c07_n1", "Dead Man's Hill"), ("c08_n1", "The most popular girl"),
      ("c09_n1", "The war tunnel"), ("c10_n1", "Nobody believes us"), ("c11_n1", "The flood"), ("c12_n1", "The tape"), ("c13_n1", "Back in 2026")]
chap = []
for k, (lid, name) in enumerate(CH):
    o = 0 if k == 0 else LN[lid]["t0"] - .4; chap.append(f"{int(o // 60)}:{int(o % 60):02d} {name}")
TITLE = "What If You Woke Up When Your Parents Were Kids?"
desc = f"""Your dad is the most boring man on Earth. Then you play a 30-year-old cassette with YOUR name on it... and wake up in 1996, in your parents' class.

Your dad? The craziest kid in town. Backflips off desks, cliff jumps, a war with the Hill Kids. Your mom? The most popular girl in school, with a real fan club. And this Saturday, the old dam is going to break.

If you woke up in your parents' class, would you be friends with them? Tell me in the comments!

Chapters:
""" + "\n".join(chap) + """

Original animated story. All characters, music and sound effects are original.

#whatif #timetravel #animation #story #1996"""
open(f"{OUT}/title_and_description.txt", "w").write(f"TITLE:\n{TITLE}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\nwhat if, parents were kids, time travel, 1996, what if animation, animated story, back in time, my dad as a kid, time capsule, story animation\n")
shutil.copy(f"{D}/out/final.mp4", f"{OUT}/what_if_parents_were_kids.mp4")
for v in "AB": shutil.copy(f"{D}/out/thumb_{v}.jpg", f"{OUT}/thumbnail_{v}_1280x720.jpg")
shutil.copy(f"{D}/gemini_thumb_prompt.txt", OUT)
print("\n".join(chap)); print(OUT)
