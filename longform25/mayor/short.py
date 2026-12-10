#!/usr/bin/env python3
"""1080x1920 Short: cold open on the storm (c08_dad4), then the election cold open c01; text CTA at the end."""
import json, subprocess
D = "/home/rasul/Desktop/Animations/longform25/mayor"; O = f"{D}/out"; G = json.load(open(f"{O}/global.json")); LN = {l["id"]: l for l in G["lines"]}
FONT = "/home/rasul/.local/share/fonts/MontserratXB.ttf"
segs = [(LN["c08_dad4"]["t0"] - .3, LN["c08_dad4"]["t1"] + .4), (LN["c01_n1"]["t0"] - .5, LN["c01_n5"]["t1"] + .6)]
hold = 2.5; k = len(segs); dur = sum(b - a for a, b in segs)
fc = [f"[0:v]split={k}" + "".join(f"[iv{j}]" for j in range(k)) + f";[0:a]asplit={k}" + "".join(f"[ia{j}]" for j in range(k))]
for j, (a, b) in enumerate(segs):
    fc.append(f"[iv{j}]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{j}];[ia{j}]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={b-a-.15:.3f}:d=0.15[a{j}]")
fc.append("".join(f"[v{j}][a{j}]" for j in range(k)) + f"concat=n={k}:v=1:a=1[cv][ca]")
fc.append(f"[cv]tpad=stop_mode=clone:stop_duration={hold}[cvp];[ca]aresample=48000,apad=pad_len={int(hold*48000)}[au]")
fc.append("[cvp]split[bgs][fgs];[bgs]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.15[bg];[fgs]scale=-2:820,crop=1080:820[fg];[bg][fg]overlay=0:560[ov]")
dt = lambda txt, y, col, size, en="": f"drawtext=fontfile={FONT}:text='{txt}':fontsize={size}:fontcolor={col}:borderw=9:bordercolor=black:x=(w-text_w)/2:y={y}" + (f":enable='{en}'" if en else "")
fc.append(f"[ov]{dt('ELECTED MAYOR', 210, 'white', 96)},{dt('AT 12 YEARS OLD', 325, '0xC6FF4A', 92)},"
          f"{dt('FULL VIDEO', 1480, 'white', 80, f'gte(t,{dur-3:.2f})')},{dt('ON OUR CHANNEL', 1580, '0xC6FF4A', 80, f'gte(t,{dur-3:.2f})')}[v]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{O}/final.mp4", "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[au]", "-r", "30",
                "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"{O}/short_mayor.mp4"], check=True)
print("short", round(dur + hold, 1), "s")
