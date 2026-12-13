"""Verify encoded picture, mastered audio, three dialogue cues, and delivery files."""
from collections import Counter
import json
import re
import subprocess

import numpy as np
from PIL import Image, ImageDraw
from scipy.signal import correlate

from bcore import FPS, I, OUT, registry, render_frame
from render import FRAMES
from short import ranges
from yaudio import FFMPEG, SR


def probe(path):
    return json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path),
    ]))


def inspect(name, width, height, expected_frames, *, contact_sheet=False):
    path = OUT / name
    data = probe(path)
    video, audio = data["streams"]
    duration = float(data["format"]["duration"])
    assert abs(duration - expected_frames/FPS) <= .05, (name, duration)
    assert int(video["nb_frames"]) == expected_frames, (name, video["nb_frames"], expected_frames)
    assert (video["width"], video["height"], video["codec_name"], video["profile"], video["pix_fmt"]) == (
        width, height, "h264", "High", "yuv420p")
    assert video["avg_frame_rate"] == "30/1", (name, video["avg_frame_rate"])
    assert audio["codec_name"] == "aac"
    assert abs(float(video["duration"]) - float(audio["duration"])) < .05
    detect = "scale=480:-2,blackdetect=d=0.03:pix_th=0.10,freezedetect=n=-60dB:d=1"
    command = FFMPEG + ["-filter_complex_threads", "1", "-i", str(path)]
    if contact_sheet:
        graph = (f"[0:v]split[check][samples];[check]{detect}[screen];"
                 "[samples]select=not(mod(n\\,300)),scale=320:180,format=rgb24[stills]")
        command += ["-filter_complex", graph, "-map", "[screen]", "-map", "0:a"]
    else:
        command += ["-vf", detect]
    command += ["-af", "ebur128=peak=true", "-threads", "1", "-f", "null", "-"]
    if contact_sheet:
        command += ["-map", "[stills]", "-an", "-vsync", "0", "-threads", "1",
                    "-c:v", "rawvideo", "-f", "rawvideo", "pipe:1"]
    result = subprocess.run(command, check=True, capture_output=True)
    log = result.stderr.decode()
    if contact_sheet:
        overview(registry(), result.stdout)
    summary = log.rsplit("Summary:", 1)[1]
    level = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summary)[1])
    peak = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", summary)[1])
    black = re.findall(r"black_start:[^\n]+", log)
    frozen = re.findall(r"freeze_start:[^\n]+", log)
    return (f"{name} | {duration:.3f} s | {expected_frames} frames | {width}×{height} at 30 fps | "
            f"{level:.1f} LUFS | {peak:.1f} dBTP | {len(black)} black and {len(frozen)} frozen events",
            [*black, *frozen], abs(level+14) <= .2 and peak <= -1 and not black and not frozen)


def overview(film, pixels):
    width, height, columns = 320, 180, 5
    frames = range(0, film.shots[-1].stop, 10*FPS)
    sheet = Image.new("RGB", (width*columns, ((len(frames)+columns-1)//columns)*(height+20)), "#212129")
    labels = ImageDraw.Draw(sheet)
    stride = width*height*3
    assert len(pixels) == len(frames)*stride
    for index, frame in enumerate(frames):
        x, y = index%columns*width, index//columns*(height+20)
        picture = Image.frombytes("RGB", (width,height), pixels[index*stride:(index+1)*stride])
        sheet.paste(picture, (x,y))
        sec = frame//FPS
        labels.text((x+5,y+height+4), f"{sec//60:02}:{sec%60:02}  {film.at(frame).id}", fill="white")
    sheet.save(OUT / "final_sheet.jpg", quality=93)


def sync(film):
    rows = []
    final = OUT / "backpack_final.mp4"
    for key in ("c02_dad1", "c07_cole1", "c12_ben2"):
        line = film.lines[key]
        sample = round(line["t0"]*SR)
        pad = SR//8
        def decode(path, start, duration):
            pcm = subprocess.check_output(FFMPEG + [
                "-v", "error", "-ss", f"{start:.9f}", "-i", str(path),
                "-t", str(duration), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-",
            ])
            return np.frombuffer(pcm, dtype=np.float32)

        original = decode(OUT / "audio.wav", sample/SR, .5)
        muxed = decode(final, (sample-pad)/SR, .75)
        delay = (np.argmax(correlate(muxed, original, mode="valid"))-pad)/SR
        assert abs(delay) <= 1/FPS, (key, delay)
        frame = round((line["t0"] + .65*(line["t1"]-line["t0"]))*FPS)
        seen = []
        bubble = I.bubble

        def capture(ctx, script, words, *args):
            seen.append((script, words))
            return bubble(ctx, script, words, *args)

        I.bubble = capture
        try:
            render_frame(frame)
        finally:
            I.bubble = bubble
        assert seen and any(script == line["text"] and words > 0 for script, words in seen), (key, seen)
        actual = subprocess.check_output(FFMPEG + [
            "-v", "error", "-ss", f"{(frame+.1)/FPS:.9f}", "-i", str(final),
            "-an", "-frames:v", "1", "-vf", "scale=320:180,format=gray", "-f", "rawvideo", "-",
        ])
        # A seek just after the frame timestamp returns the following frame.
        with Image.open(FRAMES / f"{frame+1:05d}.jpg") as source:
            ref = np.asarray(source.convert("L").resize((320,180)), dtype=np.float32)
        error = np.abs(ref.ravel()-np.frombuffer(actual, dtype=np.uint8)).mean()
        assert error < 5, (key, error)
        rows.append(f"{key} at {frame/FPS:.3f}s | audio offset {delay*1000:+.2f} ms | timed bubble visible | picture MAE {error:.2f}")
    return rows


def main():
    film = registry()
    total = film.shots[-1].stop
    short_frames = sum(stop-start for start,stop in ranges(film))
    checks = [inspect("backpack_final.mp4",1920,1080,total,contact_sheet=True),
              inspect("backpack_short.mp4",1080,1920,short_frames)]
    rows = ["Backpack finish report", f"Timeline mode real | {len(film.lines)} takes | {len(film.shots)} shots"]
    rows.append("Scan thresholds | near-black intervals ≥0.03s, frozen intervals ≥1s.")
    for summary, events, _ in checks:
        rows.extend([summary, *events])
    rows.extend(sync(film))
    chapter_audits = sorted(OUT.glob("c??_finish_qa.txt"))
    assert len(chapter_audits) == 13
    counts = Counter()
    checked = 0
    for path in chapter_audits:
        lines = path.read_text().splitlines()
        rows.append(lines[-1])
        checked += int(re.search(r": (\d+) checked", lines[-1])[1])
        counts.update(line.split()[2] for line in lines[:-1])
    assert checked == total, (checked, total)
    rows.append(f"AutoQA and static motion checks | {checked} frames | {dict(counts)}")
    audio = (OUT / "finish_audio_cues.txt").read_text()
    rows.extend([
        f"Sentence subtitle cues | {(OUT / 'backpack_final.srt').read_text().count(' --> ')}",
        "Delivery files | backpack_final.mp4, backpack_final.srt, backpack_short.mp4, short_text.txt, final_sheet.jpg.",
        "Render files | c01.mp4 through c13.mp4, matching chapter QA logs, and the numbered JPEG cache.",
        "Finish scripts | render.py, yaudio.py, assemble.py, short.py, verify_finish.py.",
        "Commands | python3 -B check_bplates.py; python3 -B render.py; python3 -B yaudio.py; "
        "python3 -B assemble.py; python3 -B short.py; python3 -B verify_finish.py",
        "Plates | 44 cached plates and 389 source frames checked with check_bplates.py.",
        "Render speed and per-shot frame counts | render_finish.log.",
        "Voice source | trimmed vo takes in vo16, matching the real alignment and mouth envelopes.",
        "Subtitle alignment | c11_jay3b was re-aligned from the original trimmed WAV with cached Whisper small.en.",
        "Teaser source ranges | " + ", ".join(f"{a/FPS:.3f}–{b/FPS:.3f}s" for a,b in ranges(film)),
        "SFX sources and timing |", audio,
    ])
    if "placeholder" in audio:
        rows.append("The sfx_library was empty and Freesound DNS failed. Temporary synthesized effects are in the exports.")
    (OUT / "report_finish.txt").write_text("\n".join(rows) + "\n")
    print("\n".join(summary for summary,_,_ in checks))
    print(f"QA totals {dict(counts)}")
    if not all(ok for _,_,ok in checks):
        raise ValueError("See report_finish.txt for delivery check failures")


if __name__ == "__main__":
    main()
