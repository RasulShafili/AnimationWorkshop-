"""Clip Shorts cut straight from the finished Luck film (like language/clips_l.py):
blurred fill + film band + quoted top text (white + yellow) + 'full story on the channel' in the last 3 s."""
import subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE / "out" / "final.mp4"
OUT = HERE / "out" / "clips"; OUT.mkdir(parents=True, exist_ok=True)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CLIPS = [  # name, start, end, white line, yellow line
    ("tvshow", 186.5, 226.4, "13 black cats", "GAVE ME A CAR.."),
    ("lottery", 155.0, 186.6, "my luck won us", "THE LOTTERY.."),
]

def esc(s):
    return s.replace("'", "’").replace(":", r"\:")

for name, a, b, white, yellow in CLIPS:
    if len(sys.argv) > 1 and name not in sys.argv[1:]:
        continue
    d = b - a
    vf = (
        "[0:v]split[bg][fg];"
        "[bg]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.18[bgb];"
        "[fg]scale=1080:-2[fgs];"
        "[bgb][fgs]overlay=0:(H-h)/2+80,"
        f"drawtext=fontfile={FONT}:text='“{esc(white)}':fontsize=88:fontcolor=white:borderw=7:bordercolor=black:x=(w-tw)/2:y=330,"
        f"drawtext=fontfile={FONT}:text='{esc(yellow)}”':fontsize=90:fontcolor=0xffe23a:borderw=8:bordercolor=black:x=(w-tw)/2:y=440,"
        f"drawtext=fontfile={FONT}:text='full story on the channel':fontsize=52:fontcolor=white:borderw=5:bordercolor=black:"
        f"x=(w-tw)/2:y=1500:enable='gte(t,{d - 3:.2f})'"
    )
    out = OUT / f"SHORT clip - {name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a}", "-t", f"{d}", "-i", str(SRC),
                    "-filter_complex", vf, "-af", f"afade=t=in:d=0.15,afade=t=out:st={d - .4:.2f}:d=0.4,loudnorm=I=-14:TP=-1.5",
                    "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(out)], check=True)
    print(out.name, round(d, 1))
