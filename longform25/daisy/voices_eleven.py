"""ElevenLabs VO for daisy (owner said "ela basla" 2027-01-01 ~22:05).
N Eric, CROW Adam (lowered), PLUM Alice (lowered), REMY Liam, DOT Jessica (raised), LENA Laura, FOREMAN George.
Account 3, about 0.40 credits per character. python3 voices_eleven.py cast|narr|all|<ids...>   ids = make these again (costs characters)."""
import json, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
import eleven_tts as E
from lines import L
HERE = Path(__file__).resolve().parent
_c = json.loads(Path("/home/rasul/Desktop/Animations/tools/eleven/voice_ids_acc3.json").read_text())
VID = {"N": "cjVigY5qzO86Huf0OWal", "BEN": _c["BEN"], "CROW": "pNInz6obpgDQGcFmaJgB", "PLUM": "Xb7hH8MSUJpSbSDYk0k2", "REMY": "TX3LPaxmHKxFdv7VOQHJ",
       "DOT": "cgSgspJ2msm6clMCkdW9", "LENA": "FGY2WhTYpPnrIDTdsKH5", "FOREMAN": "JBFqnCBsd6RMkjVDRZzb"}
RATE = .405
STAB = {"N": .5, "CROW": .55}
PITCH = {"CROW": .95, "PLUM": .94, "DOT": 1.17}
_T = """c01_c1 coldly|c01_c2 coldly|c01_c3 quietly|c01_b1 nervous|c01_c4 deadpan|c02_c1 deadpan|c02_p1 warmly|c02_b1 nervous|c02_p2 warmly|c02_r1 curious|c02_b2 nervous|c03_l1 curious|c03_c1 deadpan|c03_d1 excited
c04_c1 coldly|c04_r1 hurt|c04_c2 quietly|c05_d1 cheerfully|c05_d2 innocently|c06_p1 warmly|c06_p2 whispering|c06_p3 softly|c06_p4 wistful|c06_b1 quietly|c06_p5 surprised
c07_b1 nervous|c07_b2 quietly|c07_c1 quietly|c07_b3 pleading|c07_c2 coldly|c07_c3 shouting|c07_f1 amused|c07_b4 shouting|c07_f2 calmly|c07_c4 quietly|c07_c5 desperate, shouting|c07_d1 shouting|c07_c6 firmly|c07_b5 shouting|c07_r1 calmly|c07_b6 confused|c07_r2 quietly|c07_b7 shouting|c07_r3 shouting|c07_b8 tearful, shouting|c07_p1 softly|c07_c7 tearful, softly|c08_c1 warmly"""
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
