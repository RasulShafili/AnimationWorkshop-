"""ElevenLabs VO for lunchchef (script v2 + voices approved by the owner 2026-12-26). Account 2, resets 2027-01-22.
python3 voices_eleven.py cast|narr|all|<ids...>   ids = make these again (costs characters). Tags count as characters: only where needed.
GRUBB = Nana Margaret (library, by id), VANCE = Laura, NIA = Jessica. LIMIT = never go under this many characters left."""
import json, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
import eleven_tts as E
from lines import L
HERE = Path(__file__).resolve().parent
_c = json.loads((HERE / "voice_ids_acc2.json").read_text())
VID = {"N": "cjVigY5qzO86Huf0OWal", **_c, "GRUBB": "xIzR6egd3S3LJZbVW0c1", "VANCE": "FGY2WhTYpPnrIDTdsKH5", "NIA": "cgSgspJ2msm6clMCkdW9"}
STAB = {"N": .5}
PITCH = {}
_T = """c02_g1 stern|c02_b1 nervous|c02_g2 flat|c02_g3 low|c03_o1 baffled|c03_r1 angry|c03_a1 quietly|c04_g1 flat|c04_v1 excited
c05_o1 sad|c05_b1 quietly|c05_o2 sad|c05_b2 flat|c06_o1 hurt|c06_b1 flat|c07_r1 hurt|c07_o1 quietly|c07_b1 flat|c07_o2 hurt
c08_g1 unsure|c08_g2 sad|c08_g3 gently|c10_b1 nervous|c10_r1 softly|c10_v1 whispering|c10_b2 tearful|c10_b3 softly|c11_b1 softly
c11_g1 tearful|c12_o1 crying|c12_b1 tearful|c12_o2 crying|c12_b2 tearful|c12_o3 softly
c01_n1 amused|c01_n2 deadpan|c01_n7 low|c02_n7 softly|c03_n2 amused|c05_n2 sad|c05_n4 low|c05_n8 tense|c05_n10 sad|c05_n11 low
c07_n3 sad|c07_n11 softly|c07_n12 sad|c08_n4 low|c08_n8 softly|c09_n3 flat|c09_n6 softly|c09_n7 softly|c09_n10 sad|c10_n11 softly
c11_n1 softly|c11_n4 moved|c11_n9 softly|c12_n1 tense|c12_n3 sad|c12_n5 softly|c12_n9 warm|c13_n7 warm|c13_n8 softly|c13_n11 warm"""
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
    print(len(jobs), "lines,", need, "characters,", left, "left,", left - need, "after", flush=True)
    if a[0] == "plan" or need > left: sys.exit("nothing made")
    E._keys()
    with ThreadPoolExecutor(3) as ex: print("chars", sum(ex.map(make, jobs)))
