"""filmkit self-test. All tests: python3 longform25/pipeline/filmkit/test_filmkit.py      one: ... test_filmkit.py stale
Each test has its own throw-away film longform25/fktest_<name> (deleted afterwards) and they run side by side.
About 70 s in all. They use a tiny film (a painted wall and a moving box); `skeleton` builds the real newfilm.sh film on lib_anime."""
import json
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

PIPE = Path(__file__).resolve().parents[1]
FK = str(PIPE / "fk")
ENV = {**os.environ, "FK_WORKERS": "2", "PYTHONDONTWRITEBYTECODE": "1"}

TINY = {
    "film.toml": '''title = "t"
fps = 30
[modules]
cast = "cast"
sets = "sets"
shots = "shots"
audio = "audio_cfg"
[timeline]
lead_in = 0.5
''',
    "lines.py": '''L = [("c01", "c01_n1", "N", "one two three four"), ("c01", "c01_n2", "N", "five six seven eight"),
     ("c01", "c01_b1", "BEN", "nine ten eleven twelve")]
''',
    "cast.py": "", "audio_cfg.py": "CUES, BED, BED_FILE = {}, {}, {}\n", "motionqa_cfg.py": "",
    "sets.py": '''from PIL import Image
import numpy as np
def bake(stage):
    y, x = np.mgrid[0:1350, 0:2400]
    return Image.fromarray(np.stack([60 + x * 160 // 2400, 80 + y * 120 // 1350, (x // 40 + y // 40) % 2 * 60 + 90], 2).astype("uint8"))
''',
    "shots.py": '''import cairo
import ifnlib as I
WIDE = {"c01_n2": 400}
def register(r):
    for lid in r.line_order:
        r.cut(lid, [("wall", (1200, 675, 1.), "wide", lid, False)])
def play(c, shot, u, t, rigs):
    c.set_source_rgb(.9, .3, .2)
    c.rectangle(500 + 90 * u, 500, 200, 200); c.fill()
    c.set_source_rgb(1, 1, 1)
    I.rrect(c, 900, 300, WIDE.get(shot.action, 400), 90, 10); c.fill()
    c.set_source_rgb(0, 0, 0); c.set_font_size(50)
    e = c.text_extents("OPEN TODAY"); c.move_to(900 + WIDE.get(shot.action, 400) / 2 - e.width / 2, 365); c.show_text("OPEN TODAY")
''',
}


class Film:
    def __init__(self, name):
        self.dir = PIPE.parent / f"fktest_{name}"
        shutil.rmtree(self.dir, ignore_errors=True)
        self.dir.mkdir()
        for f, text in TINY.items():
            (self.dir / f).write_text(text)
        self.out = self.dir / "out"

    def fk(self, *args, code=0):
        r = subprocess.run([FK, str(self.dir), *args], capture_output=True, text=True, env=ENV)
        assert (r.returncode == 0) == (code == 0), f"exit {r.returncode} for {args}\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}"
        return r.stdout + r.stderr

    def draft(self):
        self.fk("timeline", "fake")
        self.fk("render", "--fake-ok", "--no-overview")
        return self

    def changed(self):
        return [ln.split()[0] for ln in (self.out / "changed.txt").read_text().splitlines()]

    def stamps(self):
        return {p.name: p.stat().st_mtime_ns for p in (self.out / "frames").glob("*.jpg")}

    def edit(self, a, b):
        p = self.dir / "shots.py"
        assert a in p.read_text()
        p.write_text(p.read_text().replace(a, b))

    def shot_frames(self, sid):
        """(first, last) from a dry run"""
        self.fk("render", "--fake-ok", "--dry-run", "--shots", sid)
        a, b = (self.out / "changed.txt").read_text().split()[1].split("-")
        return int(a), int(b)


def t_render(f):
    f.draft()
    assert len(f.changed()) == 3
    f.fk("render", "--fake-ok", "--no-overview")
    assert f.changed() == [], "a render without edits drew shots"
    f.edit('WIDE = {"c01_n2": 400}', 'WIDE = {"c01_n2": 420}')
    assert "code changed" in f.fk("render", "--fake-ok", "--no-overview") and f.changed() == ["c01_n2_01"], f.changed()
    a, b = f.shot_frames("c01_b1_01")
    f.edit("c.rectangle(500", "c.rectangle(510")                    # every shot is old now, but only one is asked for
    old = f.stamps()
    f.fk("render", "--fake-ok", "--no-overview", "--shots", "c01_b1_01")
    new = {int(k[:5]) for k, v in f.stamps().items() if v != old.get(k)}
    assert new == set(range(a, b + 1)), "--shots drew other frames"
    f.fk("render", "--shots", "c09", code=1)


def t_parallel(f):
    """two renders of the same shots at the same time: all frames complete, nothing left over"""
    f.fk("timeline", "fake")
    two = [subprocess.Popen([FK, str(f.dir), "render", "--fake-ok", "--no-overview", "--shots", "c01"], env=ENV,
                            stdout=subprocess.DEVNULL) for _ in range(2)]
    assert [p.wait() for p in two] == [0, 0]
    from PIL import Image
    for p in (f.out / "frames").iterdir():
        assert p.suffix == ".jpg", p
        Image.open(p).load()
    assert len(json.loads((f.out / "shotkeys.json").read_text())["shots"]) == 3


def t_stale(f):
    f.draft()
    assert "stale: 0 shots" in f.fk("stale")
    assert " 0 of 3 shots to check" in f.fk("stale"), "passed shots are drawn again"
    a, b = f.shot_frames("c01_n2_01")
    frames = f.out / "frames"
    shutil.copy(frames / f"{a:05d}.jpg", frames / f"{b:05d}.jpg")
    out = f.fk("stale")
    assert "stale: 1 shots" in out and "c01_n2_01" in out, out
    (frames / "00003.jpg").unlink()
    assert "stale: 2 shots (1 with missing frames)" in f.fk("stale")
    f.fk("render", "--fake-ok", "--no-overview", "--shots", "c01_n1", "c01_n2")
    assert "stale: 0 shots" in f.fk("stale")
    f.edit("c.rectangle(500", "c.rectangle(530")
    assert "stale: 3 shots" in f.fk("stale")


def t_qa(f):
    f.edit("400}", "200}")
    f.draft()
    out = f.fk("qa", "--pending", "--stride", "1", code=1)
    assert "TEXT_OUT" in out and "1 shots with hits: c01_n2_01" in out, out
    assert (f.out / "qa_pending.txt").read_text().split() == ["c01_n2_01"]
    f.fk("qa", "--no-fail")
    f.edit("200}", "400}")
    f.fk("render", "--fake-ok", "--no-overview")
    assert "0 hits" in f.fk("qa", "--pending", "--stride", "1")
    assert not (f.out / "qa_pending.txt").read_text().split()


def t_finish(f):
    """the whole path on a draft timeline; a second run keeps everything; one changed shot encodes one piece"""
    import numpy as np
    from scipy.io import wavfile
    f.fk("timeline", "fake")
    (f.dir / "vo16").mkdir()
    from scipy.signal import butter, sosfilt
    band = butter(4, [150, 4000], "band", fs=48000, output="sos")     # voice range: AAC drops the top of white noise (-1.5 LU)
    rng = np.random.default_rng(1)
    for ln in json.loads((f.out / "global.json").read_text())["lines"]:
        n = round((ln["t1"] - ln["t0"]) * 48000)
        wavfile.write(f.dir / "vo16" / f"{ln['id']}.wav", 48000, (sosfilt(band, rng.normal(0, 4000, n)) * 2.5).clip(-3e4, 3e4).astype("int16"))
    (f.dir / "film.toml").write_text(TINY["film.toml"] + "gap = 0.1\nlong_gap = 0.1\n")
    f.fk("timeline", "fake")
    out = f.fk("finish", "--fake-ok")
    assert "finish: OK" in out and "FAIL" not in out, out
    out = f.fk("finish", "--fake-ok")
    assert "0 of 3 shots to check" in out and "inputs unchanged" in out and " 0 of 1 pieces" in out, out
    f.edit("400}", "440}")
    out = f.fk("finish", "--fake-ok")
    assert "finish: OK" in out and "render" in out and " 1 of 1 pieces" in out, out
    f.edit("440}", "150}")                                                    # a QA hit stops it before the video
    assert "STOP at qa" in f.fk("finish", "--fake-ok", code=1)


def t_master(f):
    """a bad video: frozen, black and silent parts, wrong frame count"""
    f.draft()
    bad = f.out / "bad.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=1920x1080:r=30:d=6", "-f", "lavfi", "-i",
                    "anoisesrc=d=6:r=48000", "-vf", "tpad=stop_mode=clone:stop_duration=0,loop=loop=30:size=1:start=60,"
                    "drawbox=enable='between(t,5,5.5)':color=black:t=fill", "-af", "volume=enable='between(t,2,4)':volume=0",
                    "-t", "6", "-preset", "ultrafast", str(bad)], check=True)
    out = f.fk("master", "--file", str(bad), code=1)
    for name in ("frames", "loudness", "silence", "freeze", "black"):
        assert f"FAIL {name}" in out, out
    assert "PASS format" in out and (f.out / "master_sheet.jpg").stat().st_size > 3000


def t_sheet(f):
    f.draft()
    f.fk("sheet", "-n", "3")
    from PIL import Image
    im = Image.open(f.out / "sheets" / "c01_n1_01.jpg")
    assert im.width == 1600 and im.height > 800


def t_voice(f):
    out = f.fk("voice")
    assert "3 of 3 lines" in out and "dry run" in out and not (f.dir / "vo16").exists()
    out = f.fk("voice", "--engine", "eleven")
    assert "(paid)" in out and "dry run" in out
    assert "--paid-ok" in f.fk("voice", "--engine", "eleven", "--go", code=1)          # stops before the paid module is loaded
    assert "voice files missing" in f.fk("timeline", "real", code=1)


def t_jobs(f):
    sys.path.insert(0, str(PIPE))
    from filmkit import jobs

    def work(task):
        flag = f.dir / f"try_{task}"
        first = not flag.exists()
        flag.touch()
        if task == "dies" and first:
            os.kill(os.getpid(), signal.SIGKILL)
        if task == "always":
            os.kill(os.getpid(), signal.SIGKILL)
        if task == "error":
            raise ValueError("no")
        return task.upper()
    got = {t: (r, e) for t, r, e in jobs.run(work, ["a", "dies", "always", "error", "b"], 3)}
    assert got["a"][0] == "A" and got["b"][0] == "B" and got["dies"] == ("DIES", None), got
    assert "killed twice" in got["always"][1] and "ValueError" in got["error"][1], got
    code = ("import sys,time; sys.path.insert(0,%r); from filmkit import jobs\n"
            "list(jobs.run(lambda t: time.sleep(60), [1, 2], 2))" % str(PIPE))
    p = subprocess.Popen([sys.executable, "-c", code], env=ENV)
    time.sleep(1)
    kids = subprocess.run(["ps", "-o", "pid=", "--ppid", str(p.pid)], capture_output=True, text=True).stdout.split()
    p.kill(); p.wait(); time.sleep(.3)
    assert len(kids) == 2 and not any(Path(f"/proc/{k}").exists() and "Z" not in Path(f"/proc/{k}/stat").read_text().split()[2]
                                      for k in kids), "workers outlive their parent"


def t_skeleton(f):
    """newfilm.sh: draft, motion QA and sheet of the real skeleton on lib_anime"""
    shutil.rmtree(f.dir)
    subprocess.run([str(PIPE / "newfilm.sh"), f.dir.name], check=True, capture_output=True)
    f.draft()
    assert "0 hits" in f.fk("qa", "--pending", "--stride", "1")
    f.fk("sheet")


def t_scene(f):
    """everything of filmkit.lib.Scene that the proof film (2026-12-22) needed: own person, crowd, held thing, speaking pair, rise, wrong names"""
    shutil.rmtree(f.dir)
    subprocess.run([str(PIPE / "newfilm.sh"), f.dir.name], check=True, capture_output=True)
    (f.dir / "lines.py").write_text('L = [("c01", "c01_a", "PIKE", "Faster! I am not getting younger!"), ("c01", "c01_b", "N", "He gets up and walks away.")]\n')
    (f.dir / "cast.py").write_text('from filmkit.lib import K\nK.add("PIKE", "X45:elder:m")\nLEADS = ("BEN", "OMAR", "PIKE")\nHEIGHT = {w: K.height(w) for w in K.CAST}\n')
    (f.dir / "shots_c01.py").write_text('''from filmkit.chapters import beat
from filmkit.lib import A, K, OB
CUTS = [("c01_a", [beat("park_lake", (1000, 790, 1.5), "c01_a", "medium", True)]), ("c01_b", [beat("park_lake", (1330, 790, 1.4), "c01_b", "wide")])]
WAIVE, NEW_TIME, PAN = {"EYELINE": {"c01_a"}}, {"c01_b_01"}, {"c01_a": (200, 0)}


def c01_a(s):
    s.crowd(100, 620, 850, 870, 1, 4, [(0, "watch"), (1., "gasp")])
    s.pair("push_wheelchair", ("BEN", "PIKE"), (700, 940), over={"PIKE": dict(emo="angry")})
    s.flush()
    assert s.rigs["PIKE"]["pose"]["emo"] == "angry" and len([k for k in s.rigs if k.startswith("crowd")]) == 4


def c01_b(s):
    m = s.scale(940) * K.PPM
    s.rise("PIKE", OB.where("wheelchair", 1150, 940, m)["seat"], (2300, 940), t0=.1)
    s.put(941, lambda c: OB.wheelchair(c, 1150, 940, m, layer="front"))
    s.on("OMAR", "hold_box", (1750, 1010), d=-1, hold="soup_pot")
    for bad in (lambda: A.Walk("OMAR", 0, 500, stand="carry"), lambda: K.check_emo(dict(emo="suprised"))):
        try:
            bad()
        except ValueError:
            continue
        raise AssertionError("a wrong name was accepted")
''')
    f.draft()
    f.fk("qa", "--pending", "--stride", "2")


TESTS = {k[2:]: v for k, v in list(globals().items()) if k.startswith("t_")}


def main():
    if len(sys.argv) > 1:
        for name in sys.argv[1:]:
            f = Film(name)
            try:
                TESTS[name](f)
                print(f"ok   {name}")
            finally:
                shutil.rmtree(f.dir, ignore_errors=True)
        return
    todo, live, bad, t0 = [n for n in TESTS if n != "skeleton"] + ["skeleton"], {}, 0, time.time()      # the slow one first, two at a time (2 workers each)
    while todo or live:
        while todo and len(live) < 2:
            n = todo.pop()
            live[n] = subprocess.Popen([sys.executable, __file__, n], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True), time.time()
        for n, (p, t) in list(live.items()):
            if p.poll() is not None:
                text = p.stdout.read()
                print(f"{'ok  ' if not p.returncode else 'FAIL'} {n:9s} {time.time() - t:5.1f} s" + ("" if not p.returncode else "\n" + text[-2500:]), flush=True)
                bad += bool(p.returncode)
                del live[n]
        time.sleep(.1)
    print(f"filmkit self-test: {len(TESTS) - bad}/{len(TESTS)} passed in {time.time() - t0:.0f} s")
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
