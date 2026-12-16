"""Self-test: skeleton film → timeline fake → render → no-op → one-shot edit → only that shot re-renders → qa.
    python3 longform25/pipeline/filmkit/test_filmkit.py        (~20 s; makes and deletes longform25/fk_selftest_tmp)
"""
import shutil
import subprocess
from pathlib import Path

PIPE = Path(__file__).resolve().parents[1]
FILM = PIPE.parent / "fk_selftest_tmp"
FK = str(PIPE / "fk")


def fk(*args):
    r = subprocess.run([FK, str(FILM), *args], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    return r.stdout


def changed():
    return [line.split()[0] for line in (FILM / "out" / "changed.txt").read_text().splitlines()]


def main():
    shutil.rmtree(FILM, ignore_errors=True)
    try:
        subprocess.run([str(PIPE / "newfilm.sh"), FILM.name], check=True, capture_output=True)
        fk("timeline", "fake")
        fk("render", "--fake-ok", "--no-overview")
        first = changed()
        assert len(first) >= 2, first
        fk("render", "--fake-ok", "--no-overview")
        assert changed() == [], "no-op render re-rendered shots"
        shots = FILM / "shots.py"            # move FRIEND only in the dialogue shot (action hero_calls)
        shots.write_text(shots.read_text().replace(
            'CA.draw(c, "FRIEND", 1500, F,', 'CA.draw(c, "FRIEND", 1500 + 40 * (shot.action == "hero_calls"), F,'))
        out = fk("render", "--fake-ok", "--no-overview")
        assert "code changed" in out and changed() == ["c01_h1_01"], (out, changed())
        assert "0 hits" in fk("qa", "--changed"), "motionqa found hits on the skeleton"
        print("filmkit self-test OK")
    finally:
        shutil.rmtree(FILM, ignore_errors=True)


if __name__ == "__main__":
    main()
