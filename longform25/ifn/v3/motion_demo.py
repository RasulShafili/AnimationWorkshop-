"""Render isolated motion studies with the shared IFN character renderer."""
import argparse
from pathlib import Path
import subprocess
import sys

import cairo
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import ifnlib as ifn

OUT = HERE / "out"
REF = HERE / "ref"
FPS, FLOOR, HEIGHT = 30, 880, 595
HERO = ifn.Ch("Hero", "296bcd", laces="91b3ed")
FRIEND = ifn.Ch("Friend", "985784", head="30222a", hair="buns")
CLIPS = {
    "walk": (ifn.walk, 56), "walk_profile": (ifn.walk, 56),
    "run": (ifn.run, 48), "run_profile": (ifn.run, 48),
    "sit_down": (ifn.sit_down, 42), "stand_up": (ifn.stand_up, 42),
    "pick_up": (ifn.pick_up, 54), "put_down": (ifn.put_down, 54),
    "hand_off": (ifn.hand_off, 57), "turn": (ifn.turn, 36),
    "jump": (ifn.jump, 43), "wave": (ifn.wave, 48),
    "point": (ifn.point, 34), "hug": (ifn.hug, 49),
    "cry_shake": (ifn.cry_shake, 44), "laugh_bounce": (ifn.laugh_bounce, 32),
}
REFERENCE = {"walk_profile": "walk", "run_profile": "run"}
REFERENCE_CROPS = {
    "walk": (292, 125, 540, 390), "run": (66, 176, 379, 363),
    "sit_down": (300, 110, 775, 540), "stand_up": (270, 110, 635, 540),
    "pick_up": (290, 65, 680, 540), "hand_off": (285, 65, 705, 540),
    "turn": (371, 22, 670, 446), "jump": (223, 0, 778, 540),
    "cry_shake": (277, 45, 822, 540), "hug": (124, 37, 704, 540),
    "point": (108, 55, 751, 540), "wave": (130, 80, 747, 540),
    "put_down": (124, 37, 704, 540), "laugh_bounce": (190, 100, 790, 474),
}


def block(c, x, y, w, h, color):
    c.rectangle(x, y, w, h)
    c.set_source_rgb(*ifn.C(color))
    c.fill()


def chair(c, root):
    seat = FLOOR - HEIGHT * ifn.SEAT_HEIGHT
    x = root + ifn.SEAT_BACK_X * HEIGHT
    depth = ifn.SEAT_DEPTH * HEIGHT
    thickness = .031 * HEIGHT
    back_height = .235 * HEIGHT
    post = .029 * HEIGHT
    leg_height = FLOOR - seat - thickness
    block(c, x, seat + thickness, post, leg_height, "8f786c")
    block(c, x + depth - post, seat + thickness, post, leg_height, "8f786c")
    block(c, x - post, seat - back_height, post, back_height + thickness, "8f786c")
    block(c, x - 1.5 * post, seat - back_height, 1.5 * post, .107 * HEIGHT, "ad9a90")
    block(c, x, seat, depth, thickness, "796860")


def frame(name, number):
    motion, count = CLIPS[name]
    t, k = number / FPS, number / (count - 1)
    sf = ifn.surf(ifn.W, ifn.H)
    c = cairo.Context(sf)
    c.set_source_rgb(*ifn.C("f6f3ee"))
    c.paint()
    # Follow shots retain a separate parallax plane and use ground marks
    # as an observable stance check.
    root = 960
    if name.startswith(("walk", "run")):
        view = "profile" if name.endswith("profile") else "three_quarter"
        pose = motion(t, 1, view=view)
        scroll = HEIGHT * pose["travel"]
        root = ifn.feet_lock(pose, HEIGHT, root, camera_x=scroll)
        for i in range(-1, 11):
            block(c, i * 220 - (scroll * .33) % 220, FLOOR - 13, 32, 4, "e4ddd5")
    else:
        scroll = 0
        z = 1 + .029 * t
        c.translate(960, 625)
        c.scale(z, z)
        c.translate(-960, -625)
    block(c, -400, FLOOR, ifn.W + 800, 380, "ebe5dd")
    block(c, -400, FLOOR, ifn.W + 800, 2, "b9aea3")
    for i in range(-1, 13):
        block(c, i * 180 - scroll % 180, FLOOR + 3, 2, 32, "c4b9ae")

    if name in ("hand_off", "hug"):
        gap = (.50 if name == "hand_off" else .51) * HEIGHT
        first = (root - gap / 2, FLOOR, HEIGHT)
        second = (root + gap / 2, FLOOR, HEIGHT)
        a, b = motion(k, first, second) if name == "hand_off" else motion(k)
        ifn.draw_char(c, FRIEND, *second, b, t)
        ifn.draw_char(c, HERO, *first, a, t)
    else:
        if name in ("sit_down", "stand_up"):
            chair(c, root)
        if name == "point":
            pose = motion(1)
            settle = ifn.ease(t / .27)
            pose["ra"] = (pose["ra"][0] * settle, pose["ra"][1] * settle)
        elif name in ("wave", "cry_shake", "laugh_bounce"):
            pose = motion(t)
        elif not name.startswith(("walk", "run")):
            pose = motion(k)
        if name in ("pick_up", "put_down") and "grip" not in pose:
            x, y = pose["prop_contact"]
            ifn._prop_shape(c, "phone", root + (x + .032) * HEIGHT,
                            FLOOR + (y + .014) * HEIGHT, HEIGHT, 1, HEIGHT * .0042)
        ifn.draw_char(c, HERO, root, FLOOR, HEIGHT, pose, t)
    return ifn.to_pil(sf).convert("RGB")


def sample_indices(count):
    return [round(i * (count - 1) / 7) for i in range(8)]


def strip(frames, crop=None):
    result = Image.new("RGB", (1600, 166), "#f6f3ee")
    for i, source in enumerate(frames):
        if crop:
            source = source.crop(crop)
        source = source.copy()
        source.thumbnail((200, 166), Image.Resampling.LANCZOS)
        result.paste(source, (i * 200 + (200 - source.width) // 2, (166 - source.height) // 2))
    return result


def render(name, sheets_only=False):
    _, count = CLIPS[name]
    samples = sample_indices(count)
    # Eight distinct phases of one stride, rather than repeated phases.
    if name.startswith(("walk", "run")):
        samples = sample_indices(14 if name.startswith("walk") else 12)
    if name == "laugh_bounce":
        samples = list(range(8))
    previews = {}
    if sheets_only:
        previews = {i: frame(name, i) for i in samples}
    else:
        command = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pixel_format", "rgb24",
                   "-video_size", "1920x1080", "-framerate", str(FPS), "-i", "-",
                   "-c:v", "libx264", "-threads", "2", "-preset", "fast",
                   "-crf", "18", "-pix_fmt", "yuv420p", str(OUT / f"{name}.mp4")]
        with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
            for i in range(count):
                source = frame(name, i)
                encoder.stdin.write(source.tobytes())
                if i in samples:
                    previews[i] = source
            encoder.stdin.close()
            if encoder.wait():
                raise subprocess.CalledProcessError(encoder.returncode, command)
    crop = ((530, 225, 1390, 975) if name in
            ("pick_up", "put_down", "sit_down", "stand_up") else (310, 80, 1610, 1050))
    demo = strip((previews[i] for i in samples), crop=crop)
    demo.save(OUT / f"sheet_{name}.png")
    reference_name = REFERENCE.get(name, name)
    refs = sorted((REF / reference_name).glob("*.jpg"))
    if len(refs) >= 8:
        comparison = Image.new("RGB", (1600, 332))
        comparison.paste(demo, (0, 0))
        selected = (Image.open(refs[i]) for i in sample_indices(len(refs)))
        comparison.paste(strip(selected, crop=REFERENCE_CROPS[reference_name]), (0, 166))
        comparison.save(OUT / f"compare_{name}.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sheets-only", action="store_true")
    parser.add_argument("clips", nargs="*")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    for clip in args.clips or CLIPS:
        render(clip, args.sheets_only)
