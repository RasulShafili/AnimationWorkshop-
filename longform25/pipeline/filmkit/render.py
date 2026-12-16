"""Incremental 1080p JPEG render: only shots whose key changed are drawn again.

Per shot:  fields  = sha1(all Shot fields + its line timing/words + mouth envelope)
           src     = sha1(every .py in the directories that hold the film's loaded modules + film.toml + filmkit)
           key     = sha1(fields + raw pixels of `key_samples` qa_preview frames spread over the shot (first..last))
Stored in out/shotkeys.json. Fast path: fields and src unchanged and every frame file present → skip without drawing.
If src changed (any code edit, also shared ifnlib/assetlib), previews are drawn for every shot (cheap, ¼ size) and only
shots whose preview pixels or fields changed are re-rendered. Changed shots are listed in out/changed.txt
("<shot id> <first frame>-<last frame>"), the input for motionqa --shots and strip QA.
Frames past the film end are deleted. --adopt (once, for a film rendered before filmkit): shots with no stored key
and all frames on disk are trusted as current.
 --force re-renders everything; --shots <prefix ...> forces those shots.
"""
import hashlib
import json
import os
import sys
import time
from multiprocessing import get_context
from pathlib import Path

from PIL import Image, ImageDraw

from . import core
from . import film as _film

def __getattr__(name):     # legacy `from render_hd import FRAMES`
    if name == "FRAMES":
        return _film.current().frames
    raise AttributeError(name)


# ------------------------------------------------------------------ keys
def shot_fields(shot):
    line = shot.line
    env = core.envelopes().get(line["id"])
    payload = [shot.id, shot.start, shot.stop, shot.stage, list(shot.camera), shot.size, shot.action, shot.drift,
               shot.dialogue, line["id"], line["t0"], line["t1"], line["who"], line["text"], line["words"], env]
    return hashlib.sha1(json.dumps(payload, sort_keys=True, default=str).encode()).hexdigest()


def source_hash():
    """Hash of all Python source next to any loaded film/engine module (covers lazy imports in those folders)."""
    f = _film.current()
    roots = {f.dir, Path(__file__).resolve().parent}
    for m in list(sys.modules.values()):
        path = getattr(m, "__file__", None)
        if path and Path(path).resolve().is_relative_to(_film.LONGFORM):
            roots.add(Path(path).resolve().parent)
    h = hashlib.sha1()
    for root in sorted(roots):
        for p in sorted(root.glob("*.py")):
            h.update(str(p).encode())
            h.update(p.read_bytes())
    h.update((f.dir / "film.toml").read_bytes())
    return h.hexdigest()


def sample_frames(shot, n):
    span = shot.stop - shot.start - 1
    return sorted({shot.start + round(span * i / max(1, n - 1)) for i in range(n)})


def preview_key(index):
    shot = core.registry().shots[index]
    n = _film.current().cfg["render"]["key_samples"]
    h = hashlib.sha1(shot_fields(shot).encode())
    for frame in sample_frames(shot, n):
        h.update(core.render_frame(frame, shot, qa_preview=True).tobytes())
    return shot.id, h.hexdigest()


# ------------------------------------------------------------------ frames
def frame_ok(path):
    return path.is_file() and path.stat().st_size > 5000


def write_frame(frame, path, shot=None):
    q = _film.current().cfg["render"]["quality"]
    temp = path.with_name(f"{path.stem}.{os.getpid()}.tmp")
    core.render_frame(frame, shot).save(temp, format="JPEG", quality=q, subsampling=0)
    temp.replace(path)


def batch(job):
    sid, start, stop = job
    frames = _film.current().frames
    shot = next(s for s in core.registry().shots if s.id == sid)
    for i in range(start, stop):
        write_frame(i, frames / f"{i:05d}.jpg", shot)
    return sid, stop - start


def overview():
    f = _film.current()
    fps, width, height = f.fps, 640, 360
    film = core.registry()
    frames = list(range(0, film.shots[-1].stop, fps * 10))
    sheet = Image.new("RGB", (4 * width, ((len(frames) + 3) // 4) * (height + 22)), "#212129")
    labels = ImageDraw.Draw(sheet)
    for index, frame in enumerate(frames):
        x, y = index % 4 * width, index // 4 * (height + 22)
        with Image.open(f.frames / f"{frame:05d}.jpg") as image:
            sheet.paste(image.resize((width, height), Image.Resampling.LANCZOS), (x, y))
        secs = frame // fps
        labels.text((x + 4, y + height + 4), f"{secs // 60:02}:{secs % 60:02}  {film.at(frame).id}", fill="white")
    sheet.save(f.out / "overview_real.jpg", quality=93)


def _save(path, data):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(data, indent=0))
    temp.replace(path)


def check_film(film, fake_ok):
    f = _film.current()
    mode = json.loads((f.out / "global.json").read_text())["mode"]
    if mode != "real" and not fake_ok:
        raise SystemExit("timeline is 'fake' — run `timeline real` first (or pass --fake-ok for a draft render)")
    r = f.cfg["render"]
    short = [s.id for s in film.shots
             if s.duration < (r["min_narr_shot"] if s.line["who"] and not s.dialogue else r["min_shot"])]
    if short:
        raise SystemExit(f"shots below the minimum length: {short[:10]}")


def run(workers=None, force=False, only=(), dry=False, fake_ok=False, no_overview=False, adopt=False):
    f = _film.current()
    workers = workers or f.cfg["render"]["workers"]
    t0 = time.time()
    film = core.registry()
    check_film(film, fake_ok)
    shots = film.shots
    core.render_frame(shots[0].start, shots[0], qa_preview=True)      # import lazy modules before hashing / forking
    f.frames.mkdir(parents=True, exist_ok=True)
    keys_path = f.out / "shotkeys.json"
    stored = json.loads(keys_path.read_text()) if keys_path.exists() and not force else {}
    old_src = stored.get("_src")
    src = source_hash()
    entries = stored.get("shots", {})

    def frames_present(s):
        return all(frame_ok(f.frames / f"{i:05d}.jpg") for i in range(s.start, s.stop))

    fields = {s.id: shot_fields(s) for s in shots}
    todo, need_preview, keep = [], [], {}
    for index, s in enumerate(shots):
        e = entries.get(s.id)
        forced = force or any(s.id.startswith(p) for p in only)
        if not forced and e and e["fields"] == fields[s.id] and e["src"] == src and frames_present(s):
            keep[s.id] = e
        else:
            need_preview.append(index)
    ctx = get_context("fork")
    new = {}
    if need_preview:
        with ctx.Pool(workers) as pool:
            for sid, key in pool.imap_unordered(preview_key, need_preview, chunksize=2):
                new[sid] = key
    for index in need_preview:
        s = shots[index]
        e = entries.get(s.id)
        forced = force or any(s.id.startswith(p) for p in only)
        entry = dict(fields=fields[s.id], src=src, key=new[s.id])
        if not forced and frames_present(s) and (e and e.get("key") == new[s.id] or adopt and not e):
            keep[s.id] = entry          # pixels unchanged (or --adopt: trust frames rendered before shotkeys existed)
        else:
            todo.append(s)
    # The film may have become shorter: frames past the end would be stale.
    stop = shots[-1].stop
    stale = [p for p in f.frames.glob("*.jpg") if p.stem.isdigit() and int(p.stem) >= stop]
    for p in f.frames.glob("*.tmp"):
        p.unlink()
    (f.out / "changed.txt").write_text("".join(f"{s.id} {s.start}-{s.stop - 1}\n" for s in todo))
    print(f"render {f.dir.name}: {len(shots)} shots, {len(need_preview)} previewed "
          f"({'code changed' if old_src and old_src != src else 'new/forced' if need_preview else 'no change'}), "
          f"{len(todo)} to render ({sum(s.stop - s.start for s in todo)} frames), {len(stale)} stale tail frames",
          flush=True)
    if dry:
        return todo
    for p in stale:
        p.unlink()
    result = {"_src": src, "shots": dict(keep)}
    _save(keys_path, result)
    jobs = [(s.id, a, min(a + 30, s.stop)) for s in todo for a in range(s.start, s.stop, 30)]
    left = {s.id: s.stop - s.start for s in todo}
    done, total = 0, sum(left.values())
    if jobs:
        with ctx.Pool(workers) as pool:
            for i, (sid, count) in enumerate(pool.imap_unordered(batch, jobs), 1):
                done += count
                left[sid] -= count
                if left[sid] == 0:                                 # shot complete → its key becomes valid
                    result["shots"][sid] = dict(fields=fields[sid], src=src, key=new[sid])
                    _save(keys_path, result)
                if i % 30 == 0 or i == len(jobs):
                    print(f"{done}/{total} frames", flush=True)
    missing = [i for i in range(stop) if not frame_ok(f.frames / f"{i:05d}.jpg")]
    if missing:
        raise SystemExit(f"{len(missing)} frames missing after render, first {missing[0]}")
    if not no_overview:
        overview()
    print(f"render done in {time.time() - t0:.0f} s; changed shots in {f.out / 'changed.txt'}")
    return todo


def frames_to(directory, frames, png=False):
    """Render given frame numbers to <directory>/<n>.jpg (+ .png) — for proofs and spot checks; no keys touched."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    for i in frames:
        image = core.render_frame(i)
        q = _film.current().cfg["render"]["quality"]
        image.save(directory / f"{i:05d}.jpg", format="JPEG", quality=q, subsampling=0)
        if png:
            image.save(directory / f"{i:05d}.png")
        print(directory / f"{i:05d}.jpg", core.registry().at(i).id, flush=True)
