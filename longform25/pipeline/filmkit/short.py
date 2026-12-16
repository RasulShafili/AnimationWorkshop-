"""Vertical 1080×1920 short reframed from rendered film frames (Shorts are parked since 2026-12-06; kept for completeness).

Film module named in film.toml [modules] short provides:
    NAME     output file name in out/
    EDIT     one tuple per short line: ((film_shot_id, seconds|None, x_center, y_center, crop_height), ...)
             seconds None = hold to the end of that line; crop_height > 1 = letterboxed band over a blurred backdrop
    PAUSES   seconds of pause after each line
    overlay(image, t, tag, end)  draw on-screen text (tag = start of line 2, end = short length)
Voice lines: [short] lines (default short/lines.py, same L format) and vo_dir (default short/vo16).
"""
import subprocess

from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps

from . import audio as A
from . import core
from . import film as _film
from . import timeline as TL

W, H = 1080, 1920


def layout(cfg_mod):
    f = _film.current()
    fps, sc = f.fps, f.cfg["short"]
    shots = {s.id: s for s in core.registry().shots}
    script = TL.lines(f, sc["lines"])
    voice, clips, handoffs = [], [], []
    frame = 0
    for (_, lid, _, _), specs, pause in zip(script, cfg_mod.EDIT, cfg_mod.PAUSES, strict=True):
        samples = A.voice_clip(f.dir / sc["vo_dir"] / f"{lid}.wav")
        voice.append((frame / fps + .09, samples))
        handoffs.append(frame / fps)
        line_stop = frame + round((len(samples) / A.SR + .09 + pause) * fps)
        for shot_id, length, x, y, height in specs:
            end = frame + round(length * fps) if length else line_stop
            if end <= frame:
                raise ValueError(lid)
            clips.append((shots[shot_id], frame, end, x, y, height))
            frame = end
    assert sc["min_s"] * fps <= frame <= sc["max_s"] * fps, frame / fps
    return voice, clips, handoffs, frame


def crop(image, x, y, height):
    image_w, image_h = image.size
    h = round(image_h * min(height, 1))
    w = round(h * W / H) if height <= 1 else round(h * W / H * height)
    left = max(0, min(image_w - w, round(x * image_w - w / 2)))
    top = max(0, min(image_h - h, round(y * image_h - h / 2)))
    picture = image.crop((left, top, left + w, top + h))
    if height <= 1:
        return picture.resize((W, H), Image.Resampling.LANCZOS)
    backdrop = ImageOps.fit(picture, (270, 480)).filter(ImageFilter.GaussianBlur(18))
    backdrop = ImageEnhance.Brightness(backdrop).enhance(.56).resize((W, H), Image.Resampling.BILINEAR)
    band = picture.resize((W, round(W * h / w)), Image.Resampling.LANCZOS)
    start = (H - band.height) // 2
    mask = Image.new("L", band.size, 255)
    draw = ImageDraw.Draw(mask)
    for i in range(28):
        draw.line((0, i, W, i), fill=round(255 * (i + 1) / 28))
        draw.line((0, band.height - 1 - i, W, band.height - 1 - i), fill=round(255 * (i + 1) / 28))
    backdrop.paste(band, (0, start), mask)
    return backdrop


def mix(voice, clips, frames):
    fps = _film.current().fps
    m = A.Mix(frames / fps)
    for start, samples in voice:
        m.say(start, samples)
    for shot, start, stop, *_ in clips:
        start, duration = start / fps, (stop - start) / fps
        b = A.bed(shot.stage)
        if b:
            m.ambience(b, start, start + duration)
        for name, cue, *span in A.shot_effects(shot):
            m.effect(name, start + cue * duration, span[0] if span else .75, .025)
    m.write("short_audio")


def main():
    f = _film.current()
    cfg_mod = f.module("short")
    if cfg_mod is None:
        raise SystemExit("film.toml [modules] short is not set")
    fps = f.fps
    voice, clips, handoffs, frames = layout(cfg_mod)
    mix(voice, clips, frames)
    target = f.out / cfg_mod.NAME
    partial = target.with_suffix(".partial.mp4")
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-video_size", f"{W}x{H}", "-framerate", str(fps), "-i", "pipe:0",
           "-i", str(f.out / "short_audio.wav"), "-map", "0:v", "-map", "1:a",
           "-c:v", "libx264", "-threads", "3", "-preset", "veryfast", "-crf", "18",
           "-filter_threads", "1", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
           "-movflags", "+faststart", str(partial)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
        for shot, start, stop, x, y, height in clips:
            for number in range(start, stop):
                fraction = (number - start) / max(1, stop - start - 1)
                source = shot.start + round((shot.stop - shot.start - 1) * fraction)
                with Image.open(f.frames / f"{source:05d}.jpg") as image:
                    portrait = crop(image, x, y, height)
                cfg_mod.overlay(portrait, number / fps, handoffs[1] if len(handoffs) > 1 else 0, frames / fps)
                encoder.stdin.write(portrait.tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("Short encode failed")
    partial.replace(target)
    print(target)
