"""ElevenLabs VO for drawn (script v4, approved by the owner 2026-12-28). OMAR2 = Will, MAYOR = Bill, BELL = Nana Margaret, HOST = Jessica.
Account 3 (40,000 credits on 2026-12-28, resets 2027-01-28), about 0.40 credits per character.
python3 voices_eleven.py cast|narr|all|<ids...>   ids = make these again (costs characters)."""
import json, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
import eleven_tts as E
from lines import L
HERE = Path(__file__).resolve().parent
_c = json.loads((HERE / "voice_ids_acc3.json").read_text())
VID = {"N": "cjVigY5qzO86Huf0OWal", "OMAR": "SOYHLrjzK2X1ezoPC6cr", **_c, "OMAR2": "bIHbv24MWmeRgasZH58o", "MAYOR": "pqHfZKP75CvOlQylNhV4", "BELL": "xIzR6egd3S3LJZbVW0c1", "HOST": "cgSgspJ2msm6clMCkdW9"}
RATE = .405
STAB = {"N": .5}
PITCH = {}
_T = """c01_o1 deadpan|c02_o1 excited|c02_r1 quietly|c02_b1 awkward|c02_o2 curious|c02_o3 warmly|c03_m1 hopeful|c03_o1 disappointed|c04_l1 gently|c04_m1 dismissive
c05_o1 angry|c05_b1 annoyed|c05_t1 smoothly|c05_o2 hurt|c05_t2 smoothly|c06_h1 cheerful|c06_r1 quietly|c06_t1 smoothly|c06_b1 shouting|c06_r2 hurt|c06_b2 ashamed
c06_l1 gently|c07_r1 shouting|c07_b1 shouting|c07_o1 breathless|c07_r2 whispering|c07_b2 softly|c08_t1 cheerful|c08_r1 warmly|c08_b1 warmly"""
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
