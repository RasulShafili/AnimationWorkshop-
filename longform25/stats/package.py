"""upload package → ~/Desktop/YouTube_uzun_videolar/stats"""
import os, shutil, re, json
from lines import L
D = "/home/rasul/Desktop/Animations/longform25/stats"; OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/stats"; os.makedirs(OUT, exist_ok=True)
G = json.load(open(f"{D}/out/global.json")); TEXT = {i: t for c, i, w, t in L}; LN = {l["id"]: l for l in G["lines"]}
def ts(t): ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
srt = []
for l in G["lines"]:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", TEXT[l["id"]]) if p.strip()]; J = []
    for p in parts: (J.append(p) if not J or len(J[-1]) + len(p) > 78 else J.__setitem__(-1, J[-1] + " " + p))
    n = sum(map(len, J)); a = l["t0"]
    for p in J: b = a + (l["t1"] - l["t0"]) * len(p) / n; srt.append((a, b, p)); a = b
open(f"{OUT}/subtitles_en.srt", "w").write("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{p}\n" for k, (a, b, p) in enumerate(srt, 1)))
CH = [("c01_n1", "3,000 people and 40 red panels"), ("c02_n1", "The lightning headset"), ("c03_n1", "A school full of stats"), ("c04_n1", "Brock's secret"),
      ("c05_n1", "The janitor nobody remembers"), ("c06_n1", "The talent scout"), ("c07_n1", "Around the world"), ("c08_n1", "The panel I stopped reading"),
      ("c09_n1", "Mom's health: 38%"), ("c10_n1", "The bridge festival"), ("c11_n1", "Cable number nine"), ("c12_n1", "Level up"), ("c13_n1", "The girl with no panel")]
chap = []
for k, (lid, name) in enumerate(CH):
    o = 0 if k == 0 else LN[lid]["t0"] - .4; chap.append(f"{int(o // 60)}:{int(o % 60):02d} {name}")
TITLE = "What If You Could See Everyone's Stats?"
desc = ("After a lightning strike hits your gaming headset, you wake up and see a glass panel above every head: level, health, strength, luck... and one secret.\n\n"
        "Your mom ate your chocolate. The school bully is starving. The old janitor won two Olympic gold medals. And when 3,000 panels on the old city bridge "
        "turn red at the same time, nobody believes you.\n\nWhat would YOUR panel say? Tell me in the comments!\n\nChapters:\n" + "\n".join(chap) +
        "\n\nOriginal animated story. All characters, music and sound effects are original.\n\n#whatif #animation #story #superpower #stats")
TAGS = "what if, see everyone's stats, game panel, superpower, what if animation, animated story, video game in real life, level up, hidden talent, story animation"
open(f"{OUT}/title_and_description.txt", "w").write(f"TITLE:\n{TITLE}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\n{TAGS}\n")
shutil.copy(f"{D}/out/final.mp4", f"{OUT}/what_if_see_everyones_stats.mp4")
for v in "AB": shutil.copy(f"{D}/out/thumb_{v}.jpg", f"{OUT}/thumbnail_{v}_1280x720.jpg")
shutil.copy(f"{D}/gemini_thumb_prompt.txt", OUT)
print("\n".join(chap)); print(OUT)
