"""ElevenLabs VO for wrongkid (night build 2026-12-30). MOM = Sarah, HOST = Callum, GRANDMA = Nana Margaret (library, by id).
Account 3, about 0.40 credits per character. python3 voices_eleven.py cast|narr|all|<ids...>   ids = make these again (costs characters)."""
import json, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
import eleven_tts as E
from lines import L
HERE = Path(__file__).resolve().parent
_c = json.loads(Path("/home/rasul/Desktop/Animations/tools/eleven/voice_ids_acc3.json").read_text())
VID = {"N": "cjVigY5qzO86Huf0OWal", "OMAR": "SOYHLrjzK2X1ezoPC6cr", **_c, "MOM": "EXAVITQu4vr4xnSDxMaL", "HOST": "N2lVS1w4EtoT3dr4eOWO", "GRANDMA": "xIzR6egd3S3LJZbVW0c1"}
RATE = .405
STAB = {"N": .5}
PITCH = {}
_T = """c01_r1 embarrassed|c02_m1 gently|c02_b1 innocently|c03_r1 excited|c04_h1 cheerful|c04_r1 shouting|c04_b1 cold|c05_h1 laughing|c05_o1 slowly|c05_b1 quietly|c05_o2 slowly|c06_g1 quietly|c06_g2 softly|c06_g3 ashamed|c06_b1 urgent|c07_r1 surprised|c07_r2 shouting|c07_b1 firmly|c07_b2 shaky|c07_r3 straining|c07_r4 smiling|c08_h1 curious|c08_r1 proudly|c08_r2 calling"""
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
