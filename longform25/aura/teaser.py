#!/usr/bin/env python3
"""vertical teasers (1080×1920) from out/aura.mp4: cold open on the climax, then the story, spoken CTA end (never silent).
python3 teaser.py [name...]  → out/teaser_<name>.mp4"""
import sys, json, subprocess
D = "/home/rasul/Desktop/Animations/longform25/aura"; O = f"{D}/out"; G = json.load(open(f"{O}/global.json")); LN = {l["id"]: l for l in G["lines"]}
A = lambda i, d=0: LN[i]["t0"] + d; B = lambda i, d=0: LN[i]["t1"] + d
FONT = "/home/rasul/.local/share/fonts/MontserratXB.ttf"
T = {"duel": dict(segs=[(A("c08_n6", -.2), B("c08_kai2", .4)), (A("c08_n1", -.2), B("c08_n5", .5))], hook="AURA DUEL:\nWHO WINS?"),
     "spoon": dict(segs=[(A("c02_n4", -.2), B("c02_n4", .5)), (A("c01_n1", -.3), B("c01_n3", -.0)), (A("c02_mom1", -.2), B("c02_mom1", .4)), (A("c04_n4", -.2), B("c04_jay2", .4))], hook="WHAT IF YOU HAD\nUNLIMITED AURA?"),
     "stage": dict(segs=[(A("c12_n1", -.2), B("c12_n1", .3)), (A("c11_n2", -.2), B("c11_n5", .8)), (A("c12_n2", -.1), B("c12_n2", .6)), (A("c12_jay4", -.1), B("c12_max2", .8))], hook="HE GAVE UP\nINFINITE AURA"),}
for n in sys.argv[1:] or list(T):
    t = T[n]; cta = f"{D}/vo/cta/{n}.wav"
    clen = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", cta], capture_output=True, text=True).stdout); hold = clen + .5
    fc, k = [], len(t["segs"])
    fc.append(f"[0:v]split={k}" + "".join(f"[iv{j}]" for j in range(k)) + f";[0:a]asplit={k}" + "".join(f"[ia{j}]" for j in range(k)))
    for j, (a, b) in enumerate(t["segs"]):
        fc.append(f"[iv{j}]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{j}];[ia{j}]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={b - a - .12:.3f}:d=0.12[a{j}]")
    fc.append("".join(f"[v{j}][a{j}]" for j in range(k)) + f"concat=n={k}:v=1:a=1[cv][ca]")
    fc.append(f"[cv]tpad=stop_mode=clone:stop_duration={hold:.2f}[cvp];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[ct];[ca]aformat=sample_rates=48000:channel_layouts=stereo[cb];[cb][ct]concat=n=2:v=0:a=1,loudnorm=I=-14:TP=-1.5[au]")
    fc.append("[cvp]split[bgs][fgs];[bgs]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.12[bg];[fgs]scale=-2:820,crop=1080:820[fg];[bg][fg]overlay=0:560[ov]")
    h1, h2 = t["hook"].split("\n"); dur = sum(b - a for a, b in t["segs"])
    dt = lambda txt, y, col, size: f"drawtext=fontfile={FONT}:text='{txt.replace(':', chr(92) + ':')}':fontsize={size}:fontcolor={col}:borderw=9:bordercolor=black:x=(w-text_w)/2:y={y}"
    fc.append(f"[ov]{dt(h1, 210, 'white', 92)},{dt(h2, 320, '0xC6FF4A', 104)},{dt('FULL VIDEO', 1480, 'white', 80)}:enable='gte(t,{dur:.2f})',{dt('ON OUR CHANNEL', 1580, '0xC6FF4A', 80)}:enable='gte(t,{dur:.2f})',format=yuv420p[v]")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{O}/aura.mp4", "-i", cta, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[au]", "-r", "30", "-c:v", "libx264", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", f"{O}/teaser_{n}.mp4"], capture_output=True, text=True); print(r.stderr[-600:])
    print(n, round(dur + hold, 1), "s")
