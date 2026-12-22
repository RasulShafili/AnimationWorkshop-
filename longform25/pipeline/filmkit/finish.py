"""`fk <film> finish`: stale → render → qa → audio (only if its inputs changed) → assemble → master.

Stops with a non-zero exit code at the first step that finds a problem. Safe to start again: finished work is kept
(shots that passed the stale check, shots that passed motion QA, encoded pieces, the sound mix).
"""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

from . import core
from . import film as _film


def audio_key():
    """Everything the mix depends on: cues, config, timing, cuts, voice and effect files."""
    f = _film.current()
    h = hashlib.sha1((f.dir / "film.toml").read_bytes() + (f.out / "global.json").read_bytes())
    name = f.mod.get("audio")
    if name and (f.dir / f"{name}.py").exists():
        h.update((f.dir / f"{name}.py").read_bytes())
    h.update(json.dumps([[s.id, s.start, s.stop, s.stage, s.action] for s in core.registry().shots]).encode())
    folders = [f.dir / f.cfg["timeline"]["vo_dir"]]
    if f.cfg["audio"]["sfx_dir"]:
        folders.append(f.dir / f.cfg["audio"]["sfx_dir"])
    for d in folders:
        for p in sorted(d.rglob("*")):
            if p.is_file():
                h.update(f"{p.name}{p.stat().st_size}".encode())
    return h.hexdigest()


def audio_if_needed():
    f = _film.current()
    path, key = f.out / "audio.key", audio_key()
    if (f.out / "audio.wav").exists() and path.exists() and path.read_text() == key:
        print("audio: inputs unchanged, kept")
        return
    # own process: the mix holds about 1 GB, this one already holds the film and the QA modules
    env = {**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[1])}
    if subprocess.run([sys.executable, "-m", "filmkit", str(f.dir), "audio", "--out", str(f.out)], env=env).returncode:
        raise SystemExit("the sound mix failed")
    path.write_text(key)


def main(workers=None, fake_ok=False, full_qa=False, everything=False):
    from . import assemble, master, qa, render
    times, t0 = [], time.time()

    def step(name, fn):
        t = time.time()
        print(f"== {name}", flush=True)
        try:
            return fn()
        except SystemExit as e:
            if e.code not in (0, None):
                print(f"STOP at {name}: {e.code if isinstance(e.code, str) else 'see the lines above'} "
                      f"(before: {', '.join(times) or 'nothing'})", flush=True)
                raise SystemExit(1)
        finally:
            times.append(f"{name} {time.time() - t:.0f} s")
    render.check_film(core.registry(), fake_ok)
    ids = step("stale", lambda: render.stale(workers=workers, everything=everything))
    if ids:
        step("render", lambda: render.run(workers, only=ids, fake_ok=fake_ok, no_overview=True))
    step("qa", lambda: qa.main(["--stride", "1"] + ([] if full_qa else ["--pending"])
                               + (["--workers", str(workers)] if workers else [])))
    step("audio", audio_if_needed)
    step("assemble", lambda: assemble.main(workers))
    step("master", lambda: master.main(workers=workers))
    print(f"finish: OK in {time.time() - t0:.0f} s ({', '.join(times)}). Left for eyes: fk sheet, VISUAL_QA.md")
