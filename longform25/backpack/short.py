"""Cut the cold open and bridge climax into a vertical teaser."""
import subprocess

import numpy as np
from scipy.io import wavfile

from bcore import FPS, OUT, registry
from yaudio import FFMPEG, Mix, SR, loudnorm, speech_duck

CLIPS = (
    ("c01_n1_01", "c01_n2_02"),
    ("c11_n2_01", "c11_n2_03"),
    ("c11_n6_03", "c11_n6_05"),
    ("c12_ben2_01", "c12_n2_04"),
    ("c13_n5_01", "c13_n5_02"),
)


def ranges(film):
    shots = {shot.id: shot for shot in film.shots}
    for first, last in CLIPS:
        start = shots[first].start
        if first == "c11_n6_03":
            # Leave a short lead-in before “You grab her.”
            word = next(t for t, _, w in film.lines["c11_n6"]["words"] if t > start/FPS-.2 and w == "You")
            start = round((word-.12)*FPS)
        yield start, shots[last].stop


def soundtrack(clips):
    rate, raw = wavfile.read(OUT / "audio_premaster.wav", mmap=True)
    assert rate == SR
    parts = []
    for start, stop in clips:
        part = raw[start * SR//FPS:stop * SR//FPS].copy()
        fade = SR//40
        ramp = np.linspace(0, 1, fade, dtype=np.float32)[:, None]
        part[:fade] *= ramp
        part[-fade:] *= ramp[::-1]
        parts.append(part)
    track = np.concatenate(parts)
    middle_start = len(parts[0])/SR
    middle_end = middle_start + (len(parts[1])+len(parts[2]))/SR
    score = Mix(len(track)/SR)
    score.score(middle_start+.5, middle_end-.65,
                (60, None, 64, None, 67, None, 64, None, 57, None, 60, None, 64))
    track += .75 * score.foley * speech_duck(track.mean(axis=1))[:, None]
    wavfile.write(OUT / "short_premaster.wav", SR, track)
    loudnorm(OUT / "short_premaster.wav", OUT / "short_audio.wav")
    return len(track)/SR


FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def text_filter(total):
    end = f"enable='gte(t,{total-3.0:.3f})'"
    top = f"enable='lt(t,{total-3.0:.3f})'"
    d = lambda t, size, color, y, en: (f"drawtext=fontfile={FONT}:text='{t}':fontsize={size}:fontcolor={color}:"
                                       f"borderw=8:bordercolor=black:x=(w-tw)/2:y={y}:{en}")
    return ",".join([
        d("WHAT IF YOUR BACKPACK", 66, "white", 300, top),
        d("GOT 10 LBS HEAVIER", 66, "white", 395, top),
        d("EVERY DAY?", 92, "0xFFD23F", 490, top),
        d("WOULD YOU SURVIVE?", 76, "0xFFD23F", 400, end),
        d("FULL VIDEO", 83, "white", 1460, end),
        d("ON OUR CHANNEL", 66, "0xFFDA85", 1565, end),
    ])


def main():
    clips = list(ranges(registry()))
    paths = []
    final = OUT / "backpack_final.mp4"
    for i, (start, stop) in enumerate(clips):
        path = OUT / f"short_segment_{i+1}.mp4"
        subprocess.run(FFMPEG + [
            "-v", "error", "-y", "-ss", f"{start/FPS:.9f}", "-i", str(final),
            "-filter_complex_threads", "1", "-filter_complex",
            "[0:v]split[background][foreground];"
            "[background]scale=-2:480,crop=270:480,boxblur=7:2,eq=brightness=-0.24,scale=1080:1920[bg];"
            "[foreground]scale=1320:744,crop=1080:744[fg];[bg][fg]overlay=0:620,setsar=1[v]",
            "-map", "[v]", "-frames:v", str(stop-start), "-an", "-c:v", "libx264",
            "-threads", "1", "-preset", "veryfast", "-profile:v", "high", "-crf", "19",
            "-pix_fmt", "yuv420p", str(path),
        ], check=True)
        paths.append((path, stop-start))
    duration = soundtrack(clips)
    manifest = OUT / "finish_short_segments.txt"
    manifest.write_text("".join(f"file '{path.name}'\nduration {frames/FPS:.9f}\n"
                                for path,frames in paths))
    temp = OUT / "backpack_short.partial.mp4"
    subprocess.run(FFMPEG + [
        "-v", "error", "-y", "-f", "concat", "-safe", "1", "-i", str(manifest),
        "-i", str(OUT / "short_audio.wav"), "-map", "0:v", "-map", "1:a",
        "-vf", text_filter(sum(f for _, f in paths)/FPS), "-c:v", "libx264", "-threads", "1",
        "-preset", "veryfast", "-profile:v", "high", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(temp),
    ], check=True)
    temp.replace(OUT / "backpack_short.mp4")
    (OUT / "short_text.txt").write_text(
        "What If Your Backpack Got 10 Pounds Heavier Every Day?\n\n"
        "#WhatIf #Animation #Shorts\n"
    )
    print(f"Short duration {duration:.3f} s")


if __name__ == "__main__":
    main()
