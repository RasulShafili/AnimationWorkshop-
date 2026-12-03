"""upload package → ~/Desktop/YouTube_uzun_videolar/iq_alien"""
import os, shutil, re, json
from lines import L
D = "/home/rasul/Desktop/Animations/longform25/iq_alien"; OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/iq_alien"; os.makedirs(OUT, exist_ok=True)
G = json.load(open(f"{D}/out/global.json")); TEXT = {i: t for c, i, w, t in L}; LN = {l["id"]: l for l in G["lines"]}
def ts(t): ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
srt = []
for l in G["lines"]:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", TEXT[l["id"]]) if p.strip()]; J = []
    for p in parts: (J.append(p) if not J or len(J[-1]) + len(p) > 78 else J.__setitem__(-1, J[-1] + " " + p))
    n = sum(map(len, J)); a = l["t0"]
    for p in J: b = a + (l["t1"] - l["t0"]) * len(p) / n; srt.append((a, b, p)); a = b
open(f"{OUT}/subtitles_en.srt", "w").write("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{p}\n" for k, (a, b, p) in enumerate(srt, 1)))
CH = [("c01_n1", "The invasion"), ("c02_n1", "Infinite IQ"), ("c03_n1", "The ships arrive"), ("c04_n1", "The silence dome"), ("c05_n1", "The drone"),
      ("c06_n1", "The army arrives"), ("c07_n1", "The inventions"), ("c08_n1", "The lullaby"), ("c09_n1", "Inside the stadium"), ("c10_n1", "Ten minutes"),
      ("c11_n1", "The message"), ("c12_n1", "One month later")]
chap = []
for k, (lid, name) in enumerate(CH):
    o = 0 if k == 0 else LN[lid]["t0"] - .4; chap.append(f"{int(o // 60)}:{int(o % 60):02d} {name}")
TITLE = "What If You Had Infinite IQ During an Alien Invasion?"
desc = f"""Day three of the alien invasion. Every army on Earth has lost. And you are sixteen, standing on a school roof with a machine you built from a microwave, a bicycle and your grandma's hearing aid.

A silence dome that hides your street, a vacuum-cleaner drone catch, a karaoke translator for alien music, a tractor beam made from a fridge magnet, and a girl with a violin who used to hate you. Ten minutes left to talk to the mothership...

If you had infinite IQ, what is the first thing you would invent? Tell me in the comments!

Chapters:
""" + "\n".join(chap) + """

Original animated story. All characters, music and sound effects are original.

#whatif #aliens #animation #story #genius"""
open(f"{OUT}/title_and_description.txt", "w").write(f"TITLE:\n{TITLE}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\nwhat if, infinite iq, alien invasion, genius, what if animation, animated story, aliens, inventions, school story, ufo\n")
shutil.copy(f"{D}/out/iq_alien_final.mp4", f"{OUT}/what_if_infinite_iq_alien_invasion.mp4")
print("\n".join(chap)); print(OUT)
