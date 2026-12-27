"""ElevenLabs VO for gullrock (script v4 + about 7,500 credits approved by the owner 2026-12-27). Account 2, resets 2027-01-22.
python3 voices_eleven.py cast|narr|all|<ids...>   ids = make these again (costs characters). Tags count as characters: only where needed.
ARTHUR = Bill, WARDEN = Alice, TINA = Matilda (lowered), FINCH = Callum, ELSIE = Nana Margaret (library, by id).
Account 2 is charged about 0.42 credits per character on eleven_v4 (RATE, measured)."""
import json, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
import eleven_tts as E
from lines import L
HERE = Path(__file__).resolve().parent
_c = json.loads((HERE / "voice_ids_acc2.json").read_text())
VID = {"N": "cjVigY5qzO86Huf0OWal", **_c, "ARTHUR": "pqHfZKP75CvOlQylNhV4", "WARDEN": "Xb7hH8MSUJpSbSDYk0k2", "TINA": "XrExE9yKIg1WjnnlVkGX",
       "FINCH": "N2lVS1w4EtoT3dr4eOWO", "ELSIE": "xIzR6egd3S3LJZbVW0c1"}
RATE = .42
STAB = {"N": .5}
PITCH = {"TINA": .92}
_T = """c01_a1 hopeful|c01_b1 proudly|c01_w1 flat|c02_b1 awkward|c02_a1 quietly|c03_o1 deadpan|c03_t1 gruff|c04_f1 dismissive|c04_a1 quietly|c04_e1 dry
c05_w1 stern|c05_b1 nervous|c05_w2 flat|c05_f1 muttering|c05_a1 gently|c05_b2 quietly|c05_a2 gently|c06_r1 angry|c06_b1 nervous|c06_r2 stern
c06_r3 softly|c06_b2 quietly|c06_r4 softly|c06_r5 worried|c07_w1 flat|c07_w2 quietly|c07_w3 quietly|c07_a1 gently|c08_b1 whispering|c08_a1 quietly
c08_b2 desperate|c08_a2 gently|c08_b3 quietly|c08_w1 softly|c08_b4 softly|c08_w2 flat|c08_w3 softly|c09_a1 firmly|c09_b1 quietly|c09_a2 gently
c10_b1 nervous|c10_b2 ashamed|c10_b3 shouting|c10_f1 shouting|c10_o1 shouting|c11_r1 shouting|c11_f1 annoyed|c12_a1 shouting|c12_w1 quietly
c12_w2 trembling|c12_f1 breathless|c12_w3 tearful|c12_a2 gently|c12_a3 warmly|c12_w4 tearful|c13_e1 dry|c13_a1 tearful|c13_r1 casually
c01_n6 low|c04_n12 softly|c05_n8 warm|c06_n9 low|c07_n6 tense|c07_n8 low|c07_n11 sad|c07_n12 sad|c08_n9 low|c09_n5 softly|c09_n9 tense
c10_n7 low|c11_n11 softly|c11_n14 moved|c12_n6 softly|c12_n11 low|c12_n13 softly|c12_n14 softly|c12_n17 moved|c12_n19 softly|c13_n2 warm|c13_n10 warm"""
TAGS = {a.split()[0]: a.split()[1] for a in _T.replace("\n", "|").split("|")}
SAY = {"c12_n4": "Arthur's still standing by the water. It would take him four minutes to get to her. But the ferry's leaving now. He lifts up his hand."}      # spoken text where the script spelling is misread
NARR = [l for l in L if l[2] == "N"]


def spoken(lid, text):
    return (f"[{TAGS[lid]}] " if lid in TAGS else "") + SAY.get(lid, text)


def make(job):
    _, lid, who, text = job
    mp3 = HERE / "vo" / "eleven" / f"{lid}.mp3"
    prev = nxt = None
    if who == "N":
        j = [x[1] for x in NARR].index(lid)
        prev = NARR[j - 1][3] if j else None
        nxt = NARR[j + 1][3] if j + 1 < len(NARR) else None
    for k in range(3):
        try:
            n = E.tts(spoken(lid, text), VID[who], mp3, stability=STAB.get(who, .4), prev=prev, nxt=nxt)
            break
        except Exception as e:
            print(lid, "retry", type(e).__name__, str(e)[-160:], flush=True); time.sleep(5)
    else:
        print(lid, "FAILED", flush=True); return 0
    with open(HERE / "vo_log.txt", "a") as f: f.write(f"{time.strftime('%F %T')} {lid} {who} {n}\n")
    af = ["-af", f"asetrate=44100*{PITCH[who]},aresample=44100,atempo={1/PITCH[who]:.4f}"] if who in PITCH else []
    for d, ar, c in (("vo", "24000", "pcm_f32le"), ("vo16", "44100", "pcm_s16le")):
        (HERE / d).mkdir(exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", str(mp3), *af, "-ac", "1", "-ar", ar, "-c:a", c, str(HERE / d / f"{lid}.wav")], check=True)
    print(lid, who, n, "ok", flush=True)
    return n


if __name__ == "__main__":
    a = sys.argv[1:] or ["plan"]
    ids = {l[1] for l in L}
    assert not set(TAGS) - ids, set(TAGS) - ids
    if a[0] in ("cast", "narr", "all", "plan"):
        jobs = [l for l in L if (a[0] in ("all", "plan") or (l[2] == "N") == (a[0] == "narr"))
                and not (HERE / "vo" / "eleven" / f"{l[1]}.mp3").exists()]
    else:
        assert set(a) <= ids, set(a) - ids
        jobs = [l for l in L if l[1] in a]
    need, left = sum(len(spoken(l[1], l[3])) for l in jobs), max(x[1] or 0 for x in E.credits())
    print(len(jobs), "lines,", need, "characters,", left, "left,", int(left - need * RATE), "after", flush=True)
    if a[0] == "plan" or need * RATE > left: sys.exit("nothing made")
    E._keys()
    with ThreadPoolExecutor(3) as ex: print("chars", sum(ex.map(make, jobs)))
