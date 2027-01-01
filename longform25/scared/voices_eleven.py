"""ElevenLabs VO for scared (owner said yes 2027-01-01).
Account 3, about 0.40 credits per character. python3 voices_eleven.py cast|narr|all|<ids...>   ids = make these again (costs characters)."""
import json, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
import eleven_tts as E
from lines import L
HERE = Path(__file__).resolve().parent
_c = json.loads(Path("/home/rasul/Desktop/Animations/tools/eleven/voice_ids_acc3.json").read_text())
VID = {"N": "cjVigY5qzO86Huf0OWal", **_c, "MILO": "cgSgspJ2msm6clMCkdW9", "JUNO": "FGY2WhTYpPnrIDTdsKH5", "MAYOR": "pqHfZKP75CvOlQylNhV4",
       "IVY": "EXAVITQu4vr4xnSDxMaL", "DRIVER": "bIHbv24MWmeRgasZH58o", "MOM": "pFZP5JQG7iQjIQuC4Bku"}
RATE = .405
STAB = {"N": .5}
PITCH = {"MILO": 1.15, "IVY": 1.2}
_T = """c01_i1 whispering|c02_d1 nervous|c02_o1 quietly|c02_m1 playfully|c03_j1 annoyed|c03_j2 whispering|c03_b1 cheerfully|c03_j3 curious|c04_j1 annoyed|c04_m1 quietly|c04_b1 sadly
c05_b1 quietly|c05_o1 tearful|c05_y1 kindly|c05_b2 quietly|c05_b3 hurt|c05_m1 quietly|c05_b4 angrily|c06_j1 shouting|c06_b1 confused|c06_j2 excited|c06_m1 quietly|c06_j3 amazed|c06_b2 worried|c06_m2 scared
c07_b1 shouting|c07_y1 shouting|c07_i1 whispering|c07_b2 softly|c07_y2 ashamed|c07_b3 firmly|c07_m1 scared|c07_m2 tearful|c08_d1 annoyed|c08_i1 excited"""
TAGS = {a.split()[0]: a.split()[1] for a in _T.replace("\n", "|").split("|")}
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
