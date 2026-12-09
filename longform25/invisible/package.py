"""upload package → ~/Desktop/YouTube_uzun_videolar/invisible"""
import os, shutil, re, json
from lines import L
D = "/home/rasul/Desktop/Animations/longform25/invisible"; OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/invisible"; os.makedirs(OUT, exist_ok=True)
G = json.load(open(f"{D}/out/global.json")); TEXT = {i: t for c, i, w, t in L}; LN = {l["id"]: l for l in G["lines"]}
def ts(t): ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
srt = []
for l in G["lines"]:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", TEXT[l["id"]]) if p.strip()]; J = []
    for p in parts: (J.append(p) if not J or len(J[-1]) + len(p) > 78 else J.__setitem__(-1, J[-1] + " " + p))
    n = sum(map(len, J)); a = l["t0"]
    for p in J: b = a + (l["t1"] - l["t0"]) * len(p) / n; srt.append((a, b, p)); a = b
open(f"{OUT}/subtitles_en.srt", "w").write("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{p}\n" for k, (a, b, p) in enumerate(srt, 1)))
CH = [("c01_n1", "Three plates"), ("c02_n1", "No chores, no bedtime"), ("c03_n1", "Mister Maple goes viral"),
      ("c04_n1", "The ladder"), ("c05_n1", "The fake ghost"), ("c06_n1", "The guest room"),
      ("c07_n1", "Happy birthday to nobody"), ("c08_n1", "Live at midnight"), ("c09_n1", "Four plates again"), ("c10_n1", "Just in case")]
chap = []
for k, (lid, name) in enumerate(CH):
    o = 0 if k == 0 else LN[lid]["t0"] - .4; chap.append(f"{int(o // 60)}:{int(o % 60):02d} {name}")
TITLE = "What If You Were Invisible to Your Own Family?"
desc = ("You walk into the kitchen for dinner, and Mom sets three plates. There are four of you. "
        "Since this morning, your own family can't see you. Not your face. Not your voice. Only your dog still knows you're there.\n\n"
        "At first, it's amazing. No chores. No bedtime. Ice cream on the counter right next to Mom. "
        "Then a video of your cereal bowl floating across the kitchen gets four million views, and the whole internet falls in love with "
        "the ghost of Maple Street: Mister Maple. Piano notes at nine, T-shirts, TV crews, forty thousand dollars. "
        "But every week your family forgets a little more of you, and your little sister's drawing of the family starts to fade.\n\n"
        "Eight thousand people, a countdown to midnight, a million dollars, and one name your family has to remember.\n\n"
        "Would you want to be invisible to your own family? Tell me in the comments!\n\nChapters:\n" + "\n".join(chap) +
        "\n\nIs any of this real? The 'invisible gorilla' study (Simons & Chabris, 1999): about half the viewers never saw a person in a gorilla suit "
        "walk through a basketball video. The 'door study' (Simons & Levin, 1998): about half the people didn't notice the stranger they were talking to "
        "had been swapped. A dog's nose is roughly 10,000 to 100,000 times more sensitive than ours. Infrasound around 19 Hz has been linked "
        "to feelings of unease and 'ghost' sensations (Tandy & Lawrence, 1998).\n\n"
        "Original animated story. All characters, music and sound effects are original.\n\n"
        "#whatif #animation #story #family #invisible")
TAGS = "what if, what if you were invisible, invisible to your family, what if animation, animated story, family story, ghost story animation, story animation, what if scenario, emotional animation"
open(f"{OUT}/title_and_description.txt", "w").write(f"TITLE:\n{TITLE}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\n{TAGS}\n")
shutil.copy(f"{D}/out/final.mp4", f"{OUT}/what_if_you_were_invisible_to_your_own_family.mp4")
shutil.copy(f"{D}/gemini_thumb_prompt.txt", OUT)
shutil.copy("/home/rasul/Desktop/Animations/refs_watch/THUMBNAIL_STYLE_REF.png", f"{OUT}/style_reference.png")
print("\n".join(chap)); print(OUT)
