"""ElevenLabs VO for enemyking, 2027-01-01 night. Owner gave account 4 for it and said "decide alone".
N Eric, RUFUS Brian, BERTRAM Daniel, MUM Sarah, BO Liam (raised), RUBY Laura (raised), ADVISER Bill, BEN = our own voice.
python3 voices_eleven.py cast|narr|all|<ids...>   ids = make these again (costs characters)."""
import json, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
import eleven_tts as E
from lines import L
HERE = Path(__file__).resolve().parent
_c = json.loads(Path("/home/rasul/Desktop/Animations/tools/eleven/voice_ids_acc4.json").read_text())
VID = {"N": "cjVigY5qzO86Huf0OWal", "BEN": _c["BEN"], "RUFUS": "nPczCjzI2devNBz1zQrb", "BERTRAM": "onwK4e9ZLuTAKqWW03F9", "MUM": "EXAVITQu4vr4xnSDxMaL",
       "BO": "TX3LPaxmHKxFdv7VOQHJ", "RUBY": "FGY2WhTYpPnrIDTdsKH5", "ADVISER": "pqHfZKP75CvOlQylNhV4"}
RATE = .405
STAB = {"N": .5, "RUFUS": .5}
PITCH = {"BO": 1.08, "RUBY": 1.06}
_T = """c01_k1 softly|c01_o1 whispering|c01_b1 confused|c02_b1 politely|c02_t1 confused|c02_m1 quietly|c02_b2 casually|c03_b1 excited, shouting|c03_t1 delighted|c04_b1 curious|c04_r1 calmly|c04_r2 tired|c04_r3 quietly|c04_b2 nervous|c04_r4 deadpan
c05_b1 quietly|c05_m1 softly|c05_m2 softly|c05_b2 hurt|c05_m3 tenderly|c06_t1 annoyed|c06_t2 cheerfully|c06_b1 quietly|c06_k1 softly|c06_k2 gently, slowly|c06_k3 wistful|c06_b2 pleading|c06_k4 tenderly|c06_k5 seriously
c07_b1 firmly|c07_t1 annoyed|c07_g1 shocked|c07_k1 calmly|c07_k2 shouting|c07_b2 panicked, shouting|c07_k3 calmly|c07_m1 shouting|c07_m2 shouting|c07_t2 amazed|c07_k4 desperate, shouting|c07_m3 tearful, softly|c08_b1 gently"""
TAGS = {a.split(None,1)[0]: a.split(None,1)[1] for a in _T.replace("\n", "|").split("|")}
SAY = {}      # spoken text where the script spelling is misread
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
