"""Cut the real-timeline film into the vertical channel preview."""
import subprocess

from mcore import registry
from timeline import FPS, OUT

NAME = "SHORT - Money Doubled Every Day.mp4"


def main():
    shots = {shot.id: shot for shot in registry().shots}
    clips = (
        ("c16_n5_01", "c16_n5_01"),
        ("c01_n3_01", "c01_n3_03"),
        ("c02_n3_01", "c03_n2_03"),
        ("c03_n3_01", "c03_n3_02"),
    )
    hold = 3.2
    filters, concat = [], []
    inputs = []
    duration = 0
    for i, (first, last) in enumerate(clips):
        start = shots[first].start/FPS
        length = (shots[last].stop-shots[first].start)/FPS
        duration += length
        inputs.extend(["-threads", "2", "-ss", f"{start:.6f}", "-t", f"{length:.6f}",
                       "-i", str(OUT / "final.mp4")])
        filters += [
            f"[{i}:v]setpts=PTS-STARTPTS[v{i}]",
            f"[{i}:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.04,"
            f"afade=t=out:st={length-.12:.6f}:d=0.12[a{i}]",
        ]
        concat.append(f"[v{i}][a{i}]")
    filters += [
        "".join(concat)+f"concat=n={len(clips)}:v=1:a=1[wide][voice]",
        f"[wide]fps={FPS},tpad=stop_mode=clone:stop={round(hold*FPS)},split[background][foreground]",
        "[background]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.24[bg]",
        "[foreground]scale=1080:608[fg]",
        "[bg][fg]overlay=0:625[framed]",
        f"[voice]apad=pad_len={round(48000*hold)}[aud]",
    ]
    font = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    enable = f"enable='gte(t,{duration-.06:.3f})'"
    filters.append(
        f"[framed]drawtext=fontfile={font}:text='FULL VIDEO':fontsize=83:"
        f"fontcolor=white:borderw=7:x=(w-tw)/2:y=1390:{enable},"
        f"drawtext=fontfile={font}:text='ON OUR CHANNEL':fontsize=66:"
        f"fontcolor=0xFFDA85:borderw=7:x=(w-tw)/2:y=1500:{enable}[vid]"
    )
    partial = OUT / "short.partial.mp4"
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex_threads", "2",
        "-filter_complex", ";".join(filters), "-map", "[vid]", "-map", "[aud]",
        "-r", str(FPS), "-c:v", "libx264", "-threads", "4", "-preset", "fast", "-crf", "19",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
        "-shortest", str(partial),
    ], check=True)
    partial.replace(OUT / NAME)
    print(f"Short target duration {duration+hold:.2f} s")


if __name__ == "__main__":
    main()
