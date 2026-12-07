"""upload package → ~/Desktop/YouTube_uzun_videolar/timecoin"""
import os, shutil, re, json
from lines import L
D = "/home/rasul/Desktop/Animations/longform25/timecoin"; OUT = "/home/rasul/Desktop/YouTube_uzun_videolar/timecoin"; os.makedirs(OUT, exist_ok=True)
G = json.load(open(f"{D}/out/global.json")); TEXT = {i: t for c, i, w, t in L}; LN = {l["id"]: l for l in G["lines"]}
def ts(t): ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
srt = []
for l in G["lines"]:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", TEXT[l["id"]]) if p.strip()]; J = []
    for p in parts: (J.append(p) if not J or len(J[-1]) + len(p) > 78 else J.__setitem__(-1, J[-1] + " " + p))
    n = sum(map(len, J)); a = l["t0"]
    for p in J: b = a + (l["t1"] - l["t0"]) * len(p) / n; srt.append((a, b, p)); a = b
open(f"{OUT}/subtitles_en.srt", "w").write("\n".join(f"{k}\n{ts(a)} --> {ts(b)}\n{p}\n" for k, (a, b, p) in enumerate(srt, 1)))
CH = [("c01_n1", "Your life is on your wrist"), ("c02_n1", "The morning all money died"), ("c03_n1", "Kids are the richest people on Earth"),
      ("c04_n1", "Grandma has one year left"), ("c05_n1", "The Minute Bank"), ("c06_n1", "The rule nobody understood"),
      ("c07_n1", "I gave Grandma ten years"), ("c08_n1", "The Free Year trap"), ("c09_n1", "Into the tower"),
      ("c10_n1", "Noon: eight billion hands"), ("c11_n1", "After... and the infinity baby")]
chap = []
for k, (lid, name) in enumerate(CH):
    o = 0 if k == 0 else LN[lid]["t0"] - .4; chap.append(f"{int(o // 60)}:{int(o % 60):02d} {name}")
TITLE = "What If Time Became Money?"
desc = ("One morning every coin, every bill and every bank account on Earth turns to grey dust. Instead, everyone wakes up with a gold ring of light on the wrist: "
        "the years you have left to live. Milk costs three minutes. A phone costs thirty years. And suddenly the richest people on the planet aren't bankers... they're kids.\n\n"
        "But your body follows your ring. Sell years, and you get older. Buy them, and you get younger. A nine year old sells thirty years for a phone and becomes a woman of thirty nine. "
        "An old billionaire buys a whole childhood at a time. And when Grandma has only three weeks left, you do the one thing nobody can undo.\n\n"
        "If you had sixty years on your wrist, would you sell one of them? And for what? Tell me in the comments!\n\nChapters:\n" + "\n".join(chap) +
        "\n\nOriginal animated story. All characters, music and sound effects are original.\n\n"
        "#whatif #animation #story #time #superpower")
TAGS = "what if, what if time became money, time is money, time currency, what if animation, animated story, life clock, kids are rich, story animation, what if scenario"
open(f"{OUT}/title_and_description.txt", "w").write(f"TITLE:\n{TITLE}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\n{TAGS}\n")
shutil.copy(f"{D}/out/final.mp4", f"{OUT}/what_if_time_became_money.mp4")
shutil.copy(f"{D}/gemini_thumb_prompt.txt", OUT)
shutil.copy("/home/rasul/Desktop/Animations/refs_watch/THUMBNAIL_STYLE_REF.png", f"{OUT}/style_reference.png")
print("\n".join(chap)); print(OUT)
