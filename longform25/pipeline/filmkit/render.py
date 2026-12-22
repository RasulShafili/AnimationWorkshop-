"""Incremental 1080p JPEG render: only shots whose key changed are drawn again.

Per shot:  fields  = sha1(all Shot fields + its line timing/words + mouth envelope)
           src     = sha1(every .py in the directories that hold the film's loaded modules + film.toml + filmkit)
           key     = sha1(fields + raw pixels of `key_samples` qa_preview frames spread over the shot (first..last))
Stored in out/shotkeys.json. Fast path: fields and src unchanged and every frame file present → skip without drawing.
If src changed (any code edit, also shared ifnlib/assetlib), previews are drawn for every shot (cheap, ¼ size) and only
shots whose preview pixels or fields changed are re-rendered. Changed shots are listed in out/changed.txt
("<shot id> <first frame>-<last frame>"), the input for motionqa --shots and strip QA.
Frames past the film end are deleted. `--shots X` draws ONLY the shots X (exact id, or a prefix such as c03), whatever
their keys say, and leaves all others alone. One process per shot (jobs.py: worker count from free RAM and cores), one
lock per shot (out/locks), frames are written to a temp file and renamed: two renders of one film can run side by side.
Every drawn shot goes to out/qa_pending.txt; `fk qa --pending` takes it out again when it is clean.
--adopt (once, for a film rendered before shot keys existed): complete frames on disk are trusted as current.
--force re-renders everything. `stale` compares full-size frames on disk with what the code draws now.
"""
import hashlib
import io
import json
import os
import sys
import time
from pathlib import Path

from PIL import Image, ImageDraw

from . import core, jobs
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


# files that never change a picture: editing them must not start a new check of the whole film
NO_PICTURE = ("motionqa", "test_", "audio_cfg", "voice", "autoqa", "qa_")


def draws(path):
    if path.parent == Path(__file__).resolve().parent:
        return path.name in ("core.py", "film.py", "lib.py", "chapters.py")
    return not path.name.startswith(NO_PICTURE)


def source_hash():
    """Hash of the drawing source next to any loaded film/engine module (covers lazy imports in those folders)."""
    f = _film.current()
    roots = {f.dir, Path(__file__).resolve().parent}
    for m in list(sys.modules.values()):
        path = getattr(m, "__file__", None)
        if path and Path(path).resolve().is_relative_to(_film.LONGFORM):
            roots.add(Path(path).resolve().parent)
    h = hashlib.sha1()
    for root in sorted(roots):
        for p in filter(draws, sorted(root.glob("*.py"))):
            h.update(str(p).encode())
            h.update(p.read_bytes())
    for p in sorted((f.dir / "assets").rglob("*")):           # baked plates and pictures: size + mtime is enough
        if p.is_file():
            q = p.stat()
            h.update(f"{p}{q.st_size}{q.st_mtime_ns}".encode())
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


def batch(job):                         # kept for old hand-made tools (frames start..stop-1 of one shot)
    sid, start, stop = job
    frames = _film.current().frames
    shot = next(s for s in core.registry().shots if s.id == sid)
    for i in range(start, stop):
        write_frame(i, frames / f"{i:05d}.jpg", shot)
    return sid, stop - start


def draw_shot(index):
    """Child process: every frame of one shot, in order, under the shot's lock. Returns (id, frames, key)."""
    f = _film.current()
    shot = core.registry().shots[index]
    with jobs.lock(f.out / "locks", shot.id):
        for i in range(shot.start, shot.stop):
            write_frame(i, f.frames / f"{i:05d}.jpg", shot)
        return shot.id, shot.stop - shot.start, preview_key(index)[1]


def pick(only):
    """Indexes of the shots named by exact id or prefix; an unknown name is an error, not an empty render."""
    shots = core.registry().shots
    ids = {s.id for s in shots}
    for p in only:
        if not any(i.startswith(p) for i in ids):
            raise SystemExit(f"no shot '{p}' in this film")
    return [n for n, s in enumerate(shots) if any(s.id == p or p not in ids and s.id.startswith(p) for p in only)]


def frames_present(s):
    d = _film.current().frames
    return all(frame_ok(d / f"{i:05d}.jpg") for i in range(s.start, s.stop))


def pending(add=(), done=()):
    """Shots drawn but not yet through motion QA (out/qa_pending.txt); returns the current list."""
    f = _film.current()
    path = f.out / "qa_pending.txt"
    with jobs.lock(f.out / "locks", "_pending"):
        ids = path.read_text().split() if path.exists() else []
        ids = [i for i in dict.fromkeys([*ids, *add]) if i not in set(done)]
        if add or done:
            path.write_text("".join(i + "\n" for i in ids))
    return ids


def _store(entries, src):
    """Merge shot keys into out/shotkeys.json (locked: another render may be writing too)."""
    f = _film.current()
    with jobs.lock(f.out / "locks", "_shotkeys"):
        path = f.out / "shotkeys.json"
        data = json.loads(path.read_text()) if path.exists() else {}
        data["_src"] = src
        data.setdefault("shots", {}).update(entries)
        _save(path, data)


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
    if short and mode != "real":                                   # the real voice timing moves these cuts by itself (core.lock_picture)
        print(f"draft: very short shots {' '.join(short[:10])} (estimated timing; fewer beats or longer lines if they stay)", flush=True)
    elif short:
        raise SystemExit(f"shots below the minimum length: {' '.join(short[:10])}: give the line fewer beats in CUTS")


def warm():
    """Import the lazy modules before hashing and forking (children share them)."""
    shot = core.registry().shots[0]
    core.render_frame(shot.start, shot, qa_preview=True)


def _bake(stage):
    core.modules()[1].bake(stage)


def prebake(indexes, workers=None):
    """Bake every stage of these shots once, one process per stage. Films keep plates on disk (sets_cache), and shots
    drawn in parallel would otherwise bake the same plate at the same time and read half-written files."""
    f, shots = _film.current(), core.registry().shots
    path, src = f.out / "prebaked.json", source_hash()
    done = json.loads(path.read_text()) if path.exists() else {}
    done = done["stages"] if done.get("src") == src else []
    todo = sorted({shots[i].stage for i in indexes} - set(done))
    for stage, _, err in jobs.run(_bake, todo, workers):
        if err:
            print(f"prebake {stage} failed (the shot will show it): {err.strip().splitlines()[-1]}", flush=True)
        else:
            done.append(stage)
    _save(path, dict(src=src, stages=done))


def run(workers=None, force=False, only=(), dry=False, fake_ok=False, no_overview=False, adopt=False):
    f = _film.current()
    t0 = time.time()
    film = core.registry()
    check_film(film, fake_ok)
    shots = film.shots
    chosen = pick(only) if only else range(len(shots))
    warm()
    f.frames.mkdir(parents=True, exist_ok=True)
    keys_path = f.out / "shotkeys.json"
    stored = json.loads(keys_path.read_text()) if keys_path.exists() and not force else {}
    old_src, entries, src = stored.get("_src"), stored.get("shots", {}), source_hash()
    fields = {shots[i].id: shot_fields(shots[i]) for i in chosen}
    todo, need_preview, keep = [], [], {}
    for i in chosen:
        s, e = shots[i], entries.get(shots[i].id)
        if only or force:
            todo.append(i)
        elif e and e["fields"] == fields[s.id] and e["src"] == src and frames_present(s):
            keep[s.id] = e
        elif frames_present(s) and (e or adopt):
            need_preview.append(i)
        else:
            todo.append(i)
    prebake(need_preview if dry else need_preview + todo, workers)
    for i, res, err in jobs.run(preview_key, need_preview, workers):
        if err:
            raise SystemExit(f"preview of {shots[i].id} failed:\n{err}")
        sid, key = res
        e = entries.get(sid)
        if e and e.get("key") == key or adopt and not e:
            keep[sid] = dict(fields=fields[sid], src=src, key=key)   # same pixels (or --adopt: trust old frames)
        else:
            todo.append(i)
    todo.sort()
    total = sum(shots[i].stop - shots[i].start for i in todo)
    stop = shots[-1].stop                                  # the film may have become shorter: drop frames past the end
    tail = [] if only else [p for p in f.frames.glob("*.jpg") if p.stem.isdigit() and int(p.stem) >= stop]
    (f.out / "changed.txt").write_text("".join(f"{shots[i].id} {shots[i].start}-{shots[i].stop - 1}\n" for i in todo))
    n = jobs.auto_workers(workers)
    print(f"render {f.dir.name}: {len(chosen)} of {len(shots)} shots, {len(need_preview)} previewed "
          f"({'code changed' if old_src and old_src != src else 'chosen/new' if todo else 'no change'}), "
          f"{len(todo)} to render ({total} frames), {len(tail)} stale tail frames, {n} workers", flush=True)
    if dry:
        return [shots[i] for i in todo]
    for p in tail:
        p.unlink()
    if keep:
        _store(keep, src)
    done, failed = 0, []
    for i, res, err in jobs.run(draw_shot, sorted(todo, key=lambda i: shots[i].start - shots[i].stop), n):
        if err:
            failed.append(shots[i].id)
            print(f"FAILED {shots[i].id}: {err.strip().splitlines()[-1]}\n{err}", flush=True)
            continue
        sid, count, key = res
        done += count
        _store({sid: dict(fields=fields[sid], src=src, key=key)}, src)      # only now is the shot's key valid
        pending(add=[sid])
        _verified(shots[i], src)
        print(f"{sid}  {done}/{total} frames  {time.time() - t0:.0f} s", flush=True)
    if failed:
        raise SystemExit(f"{len(failed)} shots failed: {' '.join(failed)}")
    missing = [i for n in chosen for i in range(shots[n].start, shots[n].stop) if not frame_ok(f.frames / f"{i:05d}.jpg")]
    if missing:
        raise SystemExit(f"{len(missing)} frames missing after render, first {missing[0]}")
    if not no_overview and not only and todo:
        overview()
    print(f"render done in {time.time() - t0:.0f} s; changed shots in {f.out / 'changed.txt'}")
    return [shots[i] for i in todo]


# ------------------------------------------------------------------ stale check
SAMPLES = 4
DIFF, PIXELS = 24, 150          # a frame is stale when more than PIXELS of its 2M pixels differ by more than DIFF levels


def _differs(frame, shot):
    """Changed pixels between the frame on disk and what the code draws now (0 = same bytes)."""
    path = _film.current().frames / f"{frame:05d}.jpg"
    if not frame_ok(path):
        return -1
    buf = io.BytesIO()
    core.render_frame(frame, shot).save(buf, format="JPEG", quality=_film.current().cfg["render"]["quality"],
                                        subsampling=0)
    if buf.getvalue() == path.read_bytes():
        return 0
    import numpy as np
    with Image.open(buf) as a, Image.open(path) as b:
        if a.size != b.size:
            return a.size[0] * a.size[1]
        d = np.abs(np.asarray(a.convert("RGB"), np.int16) - np.asarray(b.convert("RGB"), np.int16)).max(2)
    return int((d > DIFF).sum())


def _stale_one(job):
    index, samples = job
    shot = core.registry().shots[index]
    for frame in sample_frames(shot, samples):
        n = _differs(frame, shot)
        if n < 0 or n > PIXELS:
            return frame, n
    return None


def _stamp(shot, src, samples):
    """Changes with the code, the shot, and every rewritten frame file."""
    d = _film.current().frames
    h = hashlib.sha1(f"{src}{samples}{shot_fields(shot)}".encode())
    for i in range(shot.start, shot.stop):
        q = (d / f"{i:05d}.jpg").stat()
        h.update(f"{q.st_size}.{q.st_mtime_ns}".encode())
    return h.hexdigest()


def _verified(shot, src):
    """A shot that was just drawn needs no stale check until code or frames change."""
    f = _film.current()
    with jobs.lock(f.out / "locks", "_stale_ok"):
        path = f.out / "stale_ok.json"
        ok = json.loads(path.read_text()) if path.exists() else {}
        ok[shot.id] = _stamp(shot, src, SAMPLES)
        _save(path, ok)


def stale(only=(), samples=SAMPLES, workers=None, everything=False):
    """Shots whose frames on disk are not what the code draws now. Compares `samples` full-size frames per shot (first
    ... last). A shot that passed with the same source and untouched frames is not drawn again (`everything` = do).
    Prints `id start-stop frame pixels`, writes out/stale.txt, returns the ids."""
    f, t0 = _film.current(), time.time()
    warm()
    shots, src = core.registry().shots, source_hash()
    f.out.mkdir(parents=True, exist_ok=True)
    path = f.out / "stale_ok.json"
    ok = {} if everything or not path.exists() else json.loads(path.read_text())
    todo, bad, bad_err = [], {}, []

    stamp = lambda s: _stamp(s, src, samples)
    chosen = pick(only) if only else range(len(shots))
    for i in chosen:
        if not frames_present(shots[i]):
            bad[i] = (shots[i].start, -1)
        elif ok.get(shots[i].id) != stamp(shots[i]):
            todo.append(i)
    n = jobs.auto_workers(workers)
    print(f"stale {f.dir.name}: {len(todo)} of {len(chosen)} shots to check, {samples} frames each, {n} workers", flush=True)
    prebake(todo, n)
    for (i, _), res, err in jobs.run(_stale_one, [(i, samples) for i in todo], n):
        if err:
            bad_err.append(shots[i].id)
            print(f"FAILED {shots[i].id}\n{err}", flush=True)
        elif res:
            bad[i] = res
            print(f"stale {shots[i].id} {shots[i].start}-{shots[i].stop - 1} frame {res[0]}: {res[1]} pixels differ", flush=True)
        else:
            ok[shots[i].id] = stamp(shots[i])
    with jobs.lock(f.out / "locks", "_stale_ok"):           # a render may have added shots meanwhile
        _save(path, {**(json.loads(path.read_text()) if path.exists() and not everything else {}), **ok})
    ids = [shots[i].id for i in sorted(bad)]
    (f.out / "stale.txt").write_text("".join(f"{shots[i].id} {shots[i].start}-{shots[i].stop - 1} {bad[i][0]} {bad[i][1]}\n"
                                             for i in sorted(bad)))
    missing = sum(1 for v in bad.values() if v[1] < 0)
    print(f"stale: {len(ids)} shots ({missing} with missing frames) in {time.time() - t0:.0f} s"
          + (": " + " ".join(ids[:40]) if ids else ""))
    if bad_err:
        raise SystemExit(f"{len(bad_err)} shots could not be drawn: {' '.join(bad_err)}")
    return ids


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
