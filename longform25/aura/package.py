"""upload package → ~/Desktop/YouTube_uzun_videolar/aura"""
import os, shutil, re, json
from lines import L
D = "/home/rasul/Desktop/Animations/longform25/aura"; OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/aura"; os.makedirs(f"{OUT}/teasers", exist_ok=True)
G = json.load(open(f"{D}/out/global.json")); TEXT = {i: t for c, i, w, t in L}; LN = {l["id"]: l for l in G["lines"]}
def ts(t): ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
srt = []
for l in G["lines"]:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", TEXT[l["id"]]) if p.strip()]; J = []
    for p in parts: (J.append(p) if not J or len(J[-1]) + len(p) > 78 else J.__setitem__(-1, J[-1] + " " + p))
    n = sum(map(len, J)); a = l["t0"]
    for p in J: b = a + (l["t1"] - l["t0"]) * len(p) / n; srt.append((a, b, p)); a = b
open(f"{OUT}/subtitles_en.srt", "w").write("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{p}\n" for k, (a, b, p) in enumerate(srt, 1)))
CH = [("c01_n1", "Waking up with infinite aura"), ("c02_n1", "The first morning"), ("c03_n1", "The walk to school"), ("c04_n1", "School"), ("c05_n1", "Going viral"),
      ("c06_n1", "Week two"), ("c07_n1", "The rival"), ("c08_n1", "The aura duel"), ("c09_n1", "The problem"), ("c10_n1", "Trying to lose it"), ("c11_n1", "The talent show"),
      ("c12_n1", "Zero"), ("c13_n1", "The best morning")]
chap = []
for k, (lid, name) in enumerate(CH):
    o = 0 if k == 0 else LN[lid]["t0"] - .4; chap.append(f"{int(o // 60)}:{int(o % 60):02d} {name}")
TITLE = "What If You Had Unlimited Aura?"
desc = f"""You wake up, yawn, and somewhere a crowd gasps. Every single thing you do is the coolest thing anyone has ever seen. Your aura: infinity.

Mom gets slow motion in her kitchen, a dog and a cat stop fighting to look at you, your shoe-tying video hits 10 million views, and the coolest kid in school challenges you to an aura duel. But when nobody can talk to you normally anymore, and your best friend stops sitting next to you, unlimited aura starts to feel like zero...

If you had unlimited aura for one day, what would you do first? Tell me in the comments!

Chapters:
""" + "\n".join(chap) + """

Original animated story. All characters, music and sound effects are original.

#whatif #aura #animation #story #sigma"""
open(f"{OUT}/title_and_description.txt", "w").write(f"TITLE:\n{TITLE}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\nwhat if, unlimited aura, aura, infinite aura, sigma, aura points, what if animation, animated story, school story, aura duel\n")
shutil.copy(f"{D}/out/aura.mp4", f"{OUT}/what_if_unlimited_aura.mp4")
CAP = {"duel": "The coolest kid in school challenged him to an AURA DUEL. He just tied his shoe. 👀 Full video on the channel.",
       "spoon": "He woke up with UNLIMITED AURA. Even his spoon was impressed. 😳 Full video on the channel.",
       "stage": "He had infinite aura... and gave it all up for his best friend. Full video on the channel."}
for n, c in CAP.items():
    shutil.copy(f"{D}/out/teaser_{n}.mp4", f"{OUT}/teasers/{n}.mp4")
    open(f"{OUT}/teasers/{n}_caption.txt", "w").write(c + "\n#whatif #aura #animation #sigma #story\n")
print("\n".join(chap)); print(OUT)
