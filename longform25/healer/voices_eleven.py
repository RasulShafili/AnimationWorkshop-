"""ElevenLabs VO for healer (script v4). Account 2, resets 2027-01-22. Story + voices approved by the owner 2026-12-28 16:40.
python3 voices_eleven.py cast|narr|all|<ids...>   ids = make these again (costs characters). Tags count as characters: only where needed.
AMARA = Matilda, VOSS = Daniel, PIKE = Bill, IVY = Jessica (raised). Rate measured on gullrock: 0.40 credits per character."""
import json, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
import eleven_tts as E
from lines import L
HERE = Path(__file__).resolve().parent
_c = json.loads((HERE / "voice_ids_acc2.json").read_text())
VID = {"N": "cjVigY5qzO86Huf0OWal", **_c, "AMARA": "XrExE9yKIg1WjnnlVkGX", "VOSS": "onwK4e9ZLuTAKqWW03F9",
       "PIKE": "pqHfZKP75CvOlQylNhV4", "IVY": "cgSgspJ2msm6clMCkdW9"}
RATE = .405
STAB = {"N": .5}
PITCH = {"IVY": 1.2}
_T = """c01_o1 nervous|c01_o2 shouting|c02_pk1 shouting|c02_o1 nervous|c02_r1 quietly|c04_v1 dry|c04_a1 sad|c04_o1 hurt|c05_i1 amazed|c05_r1 shocked
c05_r2 quietly|c05_b1 ashamed|c06_r1 shouting|c06_b1 cold|c06_o1 grumpy|c06_r2 sad|c06_b2 weakly|c07_r1 scared|c07_o1 shouting|c07_o2 shouting|c08_r1 warm"""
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
