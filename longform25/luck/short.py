"""Reframe film shots around the seven final Except Ben voice lines."""
import runpy
import subprocess

from PIL import Image, ImageDraw, ImageFont, ImageOps

from laudio import Mix, SR, shot_effects, voice_clip
from lcore import registry
from render import FRAMES
from timeline import FPS, OUT, ROOT

NAME = "SHORT - Except Ben (Luck).mp4"
W, H = 1080, 1920
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
# Film shot, seconds, horizontal center, vertical center, crop height.
# Rows follow the narration, then hold on Ben for the end card.
EDIT = (
    (("c02_n1_01", 2.9, .46, .54, 1.0), ("c02_n1_02", 2.13, .56, .47, .78),
     ("c03_n4_02", None, .50, .56, 2.78)),
    (("c02_n2_02", None, .37, .36, .64),),
    (("c02_n4_01", 2.74, .50, .47, 1.9), ("c02_n2_02", 2.0, .40, .42, .86),
     ("c05_n2_02", 2.16, .56, .48, 2.04), ("c06_n3_01", 2.24, .48, .61, 2.99),
     ("c06_n3_03", None, .40, .62, 2.20)),
    (("c07_jay1_01", None, .43, .63, 1.34),),
    (("c08_n2_01", 1.9, .38, .52, .75), ("c09_n4_03", 1.74, .46, .50, 2.05),
     ("c11_n3_01", 1.6, .55, .47, 1.18), ("c11_lily1_01", None, .49, .49, 1.53)),
    (("c11_n8_01", 2.2, .28, .58, 1.29), ("c11_n5_02", None, .49, .44, 1.05)),
    (("c02_n2_02", None, .39, .34, .63),),
)
PAUSES = (.20, .92, .55, .48, .74, .79, 2.35)


def layout():
    shots = {s.id: s for s in registry().shots}
    script = runpy.run_path(str(ROOT / "short" / "lines.py"))["L"]
    voice, clips, handoffs = [], [], []
    frame = 0
    for (_, lid, _, _), specs, pause in zip(script, EDIT, PAUSES, strict=True):
        samples = voice_clip(ROOT / "short" / "vo16" / f"{lid}.wav")
        voice.append((frame/FPS + .09, samples))
        handoffs.append(frame/FPS)
        line_stop = frame + round((len(samples)/SR+.09+pause)*FPS)
        for shot_id, length, x, y, height in specs:
            end = frame + round(length*FPS) if length else line_stop
            if end <= frame:
                raise ValueError(lid)
            clips.append((shots[shot_id], frame, end, x, y, height))
            frame = end
    assert 40*FPS <= frame <= 45*FPS
    return voice, clips, handoffs, frame


def crop(image, x, y, height):
    image_w, image_h = image.size
    h = round(image_h*min(height, 1))
    w = round(h*W/H) if height <= 1 else round(h*W/H*height)
    left = max(0, min(image_w-w, round(x*image_w-w/2)))
    top = max(0, min(image_h-h, round(y*image_h-h/2)))
    picture = image.crop((left, top, left+w, top+h))
    if height <= 1:
        return picture.resize((W,H), Image.Resampling.LANCZOS)
    # Preserve ensembles and TV graphics using a soft full-height extension.
    from PIL import ImageEnhance, ImageFilter
    backdrop = ImageOps.fit(picture, (270,480)).filter(ImageFilter.GaussianBlur(18))
    backdrop = ImageEnhance.Brightness(backdrop).enhance(.56).resize((W,H), Image.Resampling.BILINEAR)
    band = picture.resize((W, round(W*h/w)), Image.Resampling.LANCZOS)
    start = (H-band.height)//2
    mask = Image.new("L", band.size, 255)
    draw = ImageDraw.Draw(mask)
    for i in range(28):
        draw.line((0,i,W,i), fill=round(255*(i+1)/28))
        draw.line((0,band.height-1-i,W,band.height-1-i), fill=round(255*(i+1)/28))
    backdrop.paste(band, (0,start), mask)
    return backdrop


def overlay(image, t, tag, end):
    draw = ImageDraw.Draw(image)
    def text(value, y, size, color):
        font = ImageFont.truetype(FONT, size)
        draw.text((W//2, y), value, anchor="ma", font=font, fill=color,
                  stroke_width=7, stroke_fill="#1d1723")
    if t < 3:
        text("EVERYBODY IS", 205, 86, "white")
        text("UNLUCKY…", 312, 112, "#ffd448")
    elif tag <= t < tag+1.55:
        text("…EXCEPT", 210, 102, "white")
        text("BEN.", 328, 125, "#ffd448")
    if t >= end-3:
        text("FULL VIDEO", 1360, 98, "#ffd448")
        text("ON OUR CHANNEL", 1473, 66, "white")


def audio(voice, clips, frames):
    mix = Mix(frames/FPS)
    for start, samples in voice:
        mix.say(start, samples)
    for shot, start, stop, *_ in clips:
        start, duration = start/FPS, (stop-start)/FPS
        bed = {"kitchen": ("kitchen",), "schoolyard": ("schoolyard",), "studio": ("studio",),
               "draw_room": ("kitchen",), "market": ("cafeteria", "studio"),
               "fair": ("rain", "storm")}.get(shot.stage)
        if bed:
            mix.ambience(bed, start, start+duration)
        for name, cue, *span in shot_effects(shot):
            mix.effect(name, start+cue*duration, span[0] if span else .75, .025)
        if shot.id == "c02_n1_02":
            mix.effect("toast", start+.35, .47, .027)
        if shot.id == "c03_n4_02":
            mix.effect("splat", start+duration*.67, .35, .022)
    mix.write("short_audio")


def main():
    voice, clips, handoffs, frames = layout()
    audio(voice, clips, frames)
    target = OUT / NAME
    partial = target.with_suffix(".partial.mp4")
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-video_size", f"{W}x{H}", "-framerate", str(FPS), "-i", "pipe:0",
           "-i", str(OUT / "short_audio.wav"), "-map", "0:v", "-map", "1:a",
           "-c:v", "libx264", "-threads", "3", "-preset", "veryfast", "-crf", "18",
           "-filter_threads", "1", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
           "-movflags", "+faststart", str(partial)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
        for shot, start, stop, x, y, height in clips:
            for number in range(start, stop):
                fraction = (number-start)/max(1,stop-start-1)
                source = shot.start + round((shot.stop-shot.start-1)*fraction)
                with Image.open(FRAMES / f"{source:05d}.jpg") as image:
                    portrait = crop(image, x, y, height)
                overlay(portrait, number/FPS, handoffs[1], frames/FPS)
                encoder.stdin.write(portrait.tobytes())
            print(f"{shot.id} → {stop/FPS:.2f}s", flush=True)
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("Short encode failed")
    partial.replace(target)


if __name__ == "__main__":
    main()
