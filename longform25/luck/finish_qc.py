"""Verify dialogue coverage and run stream, loudness and picture QC on both exports."""
import json
import math
import re
import subprocess

from lcore import FPS, I, registry, render_frame
from short import NAME
from timeline import OUT


def dialogue():
    film = registry()
    counts = {"cuts": len(film.shots), "frames": film.shots[-1].stop, "dialogue_bubbles": 0}
    for shot in film.shots:
        assert shot.duration >= (1.2 if shot.line["who"] and not shot.dialogue else 1.6)
        if shot.dialogue:
            frame = math.floor((shot.line["t1"]-.12)*FPS)
            assert shot.start <= frame < shot.stop, shot.id
            original = I.bubble
            shown = []
            try:
                def observe(context, text, visible, *args):
                    shown.append((len(text.split()), visible))
                    return original(context, text, visible, *args)
                I.bubble = observe
                render_frame(frame, shot)
            finally:
                I.bubble = original
            assert len(shown) == 1 and shown[0][0] == shown[0][1], (shot.id, shown)
            counts["dialogue_bubbles"] += 1
    return counts


def call(command):
    return subprocess.run(command, check=True, capture_output=True, text=True)


def check(path, size, duration):
    info = json.loads(call(["ffprobe", "-v", "error", "-show_format", "-show_streams",
                            "-of", "json", str(path)]).stdout)
    video, audio = info["streams"]
    assert (video["width"], video["height"], video["codec_name"], video["avg_frame_rate"]) == (*size, "h264", "30/1")
    assert audio["codec_name"] == "aac" and audio["channels"] == 2
    assert abs(float(info["format"]["duration"])-duration) < .06
    log = call(["ffmpeg", "-hide_banner", "-nostats", "-threads", "2", "-i", str(path),
                "-filter_threads", "1", "-vf", "scale=480:-2,blackdetect=d=0.10:pix_th=.09,freezedetect=n=-60dB:d=0.7",
                "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    (OUT / f"finish_qc_{'film' if size[0] == 1920 else 'short'}.log").write_text(log)
    summary = log.rsplit("Summary:", 1)[1]
    loudness = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summary)[1])
    peak = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", summary)[1])
    black = [line for line in log.splitlines() if "black_start:" in line]
    frozen = [line for line in log.splitlines() if "freeze_start:" in line]
    result = dict(duration=float(info["format"]["duration"]), frames=int(video["nb_frames"]),
                  width=size[0], height=size[1], lufs=loudness, true_peak_dbtp=peak,
                  aac_bitrate=int(audio["bit_rate"]), black=black, frozen=frozen)
    assert abs(loudness+14) <= .5 and peak <= -1, result
    return result


def main():
    from short import layout

    timeline = dialogue()
    print(timeline, flush=True)
    long = check(OUT/"final.mp4", (1920,1080), timeline["frames"]/FPS)
    print(long, flush=True)
    short = check(OUT/NAME, (1080,1920), layout()[-1]/FPS)
    print(short, flush=True)
    (OUT/"finish_qc.json").write_text(json.dumps(dict(timeline=timeline, film=long, short=short), indent=2)+"\n")


if __name__ == "__main__":
    main()
