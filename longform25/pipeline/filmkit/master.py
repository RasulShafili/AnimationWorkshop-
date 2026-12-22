"""Check a finished video file: `master` prints PASS/FAIL lines, writes out/master.txt + out/master_sheet.jpg and exits
non-zero when something fails.

Checked: codec, size, fps, frame count and length against the shot list, black picture, freezes, silence, loudness
(-14 ±1 LUFS), true peak. The picture is decoded in slices side by side; the slices overlap, so a freeze on a border
is seen too.
"""
import json
import os
import re
import subprocess
from collections import namedtuple

from . import core, jobs
from . import film as _film

FREEZE_S, BLACK_S, SILENCE_S, OVERLAP = .4, .1, .8, 2.
Check = namedtuple("Check", "ok name detail")


def _log(*args):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-nostdin", *map(str, args)], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr[-800:])
    return r.stderr


def _slice(job):
    """(freezes, blacks) as (start, seconds) lists for one slice of the picture."""
    path, a, length = job
    log = _log("-threads", 3, "-ss", f"{a:.3f}", "-t", f"{length:.3f}", "-i", path, "-an", "-vf",
               f"scale=640:-2,blackdetect=d={BLACK_S}:pix_th=0.10:pic_th=0.98,freezedetect=n=-60dB:d={FREEZE_S}",
               "-f", "null", "-")
    fr = [a + float(x) for x in re.findall(r"freeze_start: ([\d.]+)", log)]
    fd = [float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", log)]
    fd += [a + length - x for x in fr[len(fd):]]            # still frozen at the end of the slice
    bl = [(a + float(x), float(y)) for x, y in re.findall(r"black_start:([\d.]+).*?black_duration:([\d.]+)", log)]
    return "v", list(zip(fr, fd)), bl


def _audio(path):
    log = _log("-threads", 1, "-i", path, "-vn", "-af", f"ebur128=peak=true:framelog=verbose,silencedetect=n=-50dB:d={SILENCE_S}",
               "-f", "null", "-")
    tail = log[log.rindex("Summary:"):]
    num = lambda k: float(re.search(k + r":\s+(-?[\d.]+|-inf)", tail)[1])
    st = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    sd = [float(x) for x in re.findall(r"silence_duration: ([\d.]+)", log)]
    return "a", num("I"), num("Peak"), [(s, sd[i] if i < len(sd) else None) for i, s in enumerate(st)]


def _sheet(job):
    path, dest, total = job
    every = max(1., total / 48)
    _log("-y", "-threads", 2, "-skip_frame", "nokey" if every > 9 else "default", "-i", path, "-an", "-vf",
         f"fps=1/{every:.3f},scale=266:-2,tile=6x8", "-frames:v", 1, "-q:v", 4, dest)
    return ("s",)


def _do(task):
    return {"slice": _slice, "audio": _audio, "sheet": _sheet}[task[0]](task[1])


def _join(spans, gap=.1):
    """Merge spans that slices saw twice."""
    out = []
    for a, d in sorted(spans):
        if out and a <= out[-1][0] + out[-1][1] + gap:
            out[-1][1] = max(out[-1][1], a + d - out[-1][0])
        else:
            out.append([a, d])
    return out


def check(path, frames=None, fps=30, loudness=-14., workers=None, sheet=None):
    """List of Check for a video file. frames: expected count (None = do not compare)."""
    info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-show_streams", "-show_format", "-of",
                                      "json", str(path)], check=True, capture_output=True, text=True).stdout)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if not v or not a:
        return [Check(False, "streams", "picture or sound stream is missing")]
    count, total = int(v["nb_read_packets"]), float(info["format"]["duration"])
    res = [Check((v["codec_name"], v["width"], v["height"], v["r_frame_rate"]) == ("h264", 1920, 1080, f"{fps}/1"), "format",
                 f"{v['codec_name']} {v['width']}x{v['height']} {v['r_frame_rate']} fps, {a['codec_name']} {a['sample_rate']} Hz"),
           Check(frames is None or count == frames, "frames", f"{count}" + (f", expected {frames}" if frames else "")),
           Check(abs(float(a.get("duration", total)) - count / fps) < .12 and abs(total - count / fps) < .12, "length",
                 f"file {total:.2f} s, picture {count / fps:.2f} s, sound {float(a.get('duration', total)):.2f} s")]
    n = min(jobs.auto_workers(workers, 350), max(1, (os.cpu_count() or 4) // 2))
    step = max(20., total / max(1, n))
    tasks = [("audio", path)] + ([("sheet", (path, sheet, total))] if sheet else [])
    x = 0.
    while x < total - .05:
        tasks.append(("slice", (path, x, min(step + OVERLAP, total - x))))
        x += step
    freezes, blacks = [], []
    for task, r, err in jobs.run(_do, tasks, n, 350):
        if err:
            res.append(Check(False, task[0], err.strip().splitlines()[-1]))
        elif r[0] == "v":
            freezes += r[1]; blacks += r[2]
        elif r[0] == "a":
            _, lufs, peak, quiet = r
            res.append(Check(abs(lufs - loudness) <= 1, "loudness", f"{lufs:.1f} LUFS (target {loudness:g})"))
            res.append(Check(peak <= -.5, "true peak", f"{peak:.1f} dBTP"))
            res.append(Check(not quiet, "silence", ", ".join(f"{s:.1f} s ({d or 0:.1f} s long)" for s, d in quiet[:8]) or "none"))
    def spans(q):
        return ", ".join(f"frame {round(s * fps)} ({d:.2f} s)" for s, d in q[:8]) + (f" … {len(q)} in all" if len(q) > 8 else "")
    freezes, blacks = _join(freezes), _join(blacks)
    res.append(Check(not freezes, "freeze", spans(freezes) or "none"))
    res.append(Check(not blacks, "black", spans(blacks) or "none"))
    return res


def main(path=None, workers=None):
    f = _film.current()
    path = path or f.out / "final.mp4"
    shots = core.registry().shots
    res = check(path, shots[-1].stop, f.fps, f.cfg["audio"]["loudness"], workers, f.out / "master_sheet.jpg")
    text = "".join(f"{'PASS' if c.ok else 'FAIL'} {c.name:10s} {c.detail}\n" for c in res)
    (f.out / "master.txt").write_text(text)
    print(text + f"sheet: {f.out / 'master_sheet.jpg'} (look at it)")
    if not all(c.ok for c in res):
        raise SystemExit(1)
