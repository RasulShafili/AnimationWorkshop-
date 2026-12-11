"""Register line-relative shots and render 1920×1080 frames at 30 fps."""
import argparse
from bisect import bisect_right
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
import json
import math
from multiprocessing import get_context

import cairo
from PIL import Image, ImageDraw

import mcast as Cast
import autoqa as Q
import camera as CM
import ifnlib as I
import sets_kit as K
from timeline import FPS, OUT

W, H = 1920, 1080


@dataclass(frozen=True)
class Shot:
    id: str
    line: dict
    start: int
    stop: int
    stage: str
    camera: tuple
    size: str
    action: str
    drift: int
    dialogue: bool

    @property
    def duration(self):
        return (self.stop - self.start) / FPS


class Registry:
    def __init__(self, timeline):
        self.lines = {line["id"]: line for line in timeline["lines"]}
        self.line_order = list(self.lines)
        self.total = timeline["total"]
        self.shots = []
        self.starts = []

    def cut(self, lid, beats):
        """Divide the line among its authored beats, including the following pause."""
        line = self.lines[lid]
        following = self.line_order[self.line_order.index(lid) + 1:]
        stop = round((self.lines[following[0]]["t0"] if following else self.total) * FPS)
        start = round(line["t0"] * FPS) if self.shots else 0
        count = max(math.ceil((stop - start) / (5 * FPS)), len(beats))
        if count > len(beats):
            beats = tuple(beats[i % len(beats)] for i in range(count))
        for index, (stage, camera, size, action, dialogue) in enumerate(beats):
            a = start + round((stop - start) * index / count)
            b = start + round((stop - start) * (index + 1) / count)
            if self.shots and a != self.shots[-1].stop:
                raise ValueError(f"Gap or overlap before {lid}")
            self.starts.append(a)
            self.shots.append(Shot(f"{lid}_{index + 1:02}", line, a, b, stage,
                                   camera, size, action, (-1) ** index, dialogue))

    def at(self, frame):
        index = bisect_right(self.starts, frame) - 1
        if index < 0 or frame >= self.shots[-1].stop:
            raise IndexError(frame)
        return self.shots[index]


@lru_cache(maxsize=1)
def registry():
    from msh_a import register
    from msh_b import register as register_b

    result = Registry(json.loads((OUT / "global.json").read_text()))
    register(result)
    register_b(result)
    from msh_c import register as register_c

    register_c(result)
    return result


@lru_cache(maxsize=1)
def envelopes():
    return json.loads((OUT / "env.json").read_text())


def speaking(shot, t):
    line = shot.line
    if not line["who"] or not line["t0"] <= t < line["t1"]:
        return 0
    index = int((t - line["t0"]) * FPS)
    envelope = envelopes().get(line["id"])
    if envelope is not None:
        return I.clamp((envelope[min(index, len(envelope) - 1)] - .1) * 1.6)
    return .18 + .65 * abs(math.sin(index * .64))


@lru_cache(maxsize=30)
def background(name, tod, size, zoom, options):
    blur = CM.depth_blur(size) / zoom
    if name.startswith("money:"):
        import msets
        return msets.bake(name.split(":")[1])
    if name == "kitchen" and tod == "night":
        night = K.bake(name, tod, blur=blur * .45, **dict(options))
        day = K.bake(name, "day", blur=blur * .45, **dict(options))
        lifted = Image.blend(night, day, .25)
        glass = (1160, 340, 1605, 602)
        lifted.paste(night.crop(glass), glass[:2])
        return lifted
    return K.bake(name, tod, blur=blur, **dict(options))


@lru_cache(maxsize=6)
def painted_background(name, tod, size, zoom, options):
    return I.from_pil(background(name, tod, size, zoom, options).convert("RGBA"))


def render_frame(frame, shot=None, *, qa_preview=False):
    from msh_a import STAGES, play
    import msh_b
    import msh_c

    shot = shot or registry().at(frame)
    u = (frame - shot.start) / FPS
    t = frame / FPS
    cx, cy, zoom = shot.camera
    base = CM.cam(cx, cy, zoom)
    camera = CM.push(base, u, shot.duration, .022 if shot.action == "flight" else .034)
    camera["cx"] += 48 * shot.drift * u / zoom
    if shot.action == "impact":
        camera = CM.shake(camera, u, .46, amp=13, dur=.35)
    if shot.stage == "crest":
        camera = CM.handheld(camera, u, 13)
        camera = CM.shake(camera, u, 1.12, amp=20)
    second = shot.stage in msh_b.STAGES
    stages = msh_c.STAGES if shot.stage in msh_c.STAGES else msh_b.STAGES if second else STAGES
    name, tod, options = stages[shot.stage]
    if stages is msh_c.STAGES:
        play = msh_c.play
        if shot.action in {"door", "break"}:
            camera = CM.shake(camera, u, .34, amp=21, dur=.49)
        camera = CM.clamp_cam(camera)
    if second:
        play = msh_b.play
        if shot.action in {"plan", "flight", "doorway"}:
            name = "money:airdrop"
        camera = CM.clamp_cam(camera)
    rigs = {}
    # Cairo device scale retains full-resolution coordinates for autoqa and bubbles.
    scale = .25 if qa_preview else 1
    surface = I.surf(round(W * scale), round(H * scale))
    surface.set_device_scale(scale, scale)
    c = cairo.Context(surface)
    c.save()
    CM.apply(c, CM.clamp_cam(camera))
    c.set_source_surface(painted_background(name, tod, shot.size, zoom, options))
    c.paint()
    play(c, shot, u, t, rigs)
    c.restore()
    line = shot.line
    if shot.dialogue and line["who"] in rigs and line["t0"] <= t:
        aligned = line["words"]
        spoken = sum(start <= t + .06 for start, _, _ in aligned)
        word_count = len(line["text"].split())
        visible = (word_count if t >= line["t1"] - .20 else
                   math.ceil(spoken / max(1, len(aligned)) * word_count))
        if visible:
            hx, hy, radius = rigs[line["who"]]["head"]
            px, py = CM.world_to_screen(camera, hx, hy)
            rx, _ = CM.world_to_screen(camera, hx + radius, hy)
            side = 1 if px <= W * .52 else -1
            if shot.action == "loyal":
                side = -1
            bx = I.clamp(px + side * (abs(rx - px) + 385), 345, W - 345)
            by = I.clamp(py - 330, 95, H - 95)
            if shot.action == "loyal":
                by = max(by, 166)
            I.bubble(c, line["text"], visible, bx, by,
                     (px + side * abs(rx - px) * .82, py + 14),
                     (t - max(line["t0"], shot.start / FPS)) * FPS, 40, 520)
    return I.to_pil(surface).convert("RGB")


def inspect_shot(shot, every_frame):
    counts, samples, checked = Counter(), {}, 0
    middle = (shot.start + shot.stop) // 2
    frames = []
    sample = None
    for frame in range(shot.start, shot.stop) if every_frame else [middle]:
        Q.begin(shot.id, wide=shot.size == "wide",
                allow_touch=(("MOM", "OWEN"), ("MOM", "ROSIE"), ("OWEN", "ROSIE"))
                if shot.action in {"join", "family_hug", "carry", "reunion"} else ())
        image = render_frame(frame, shot, qa_preview=every_frame and frame != middle)
        for code, detail in Q.end():
            counts[code] += 1
            samples.setdefault(code, (frame, detail))
        checked += 1
        if every_frame:
            frames.append(image.resize((240, 135), Image.Resampling.BOX))
        if frame == middle:
            sample = image.resize((520, 292), Image.Resampling.LANCZOS)
    for second, difference in Q.static_check(frames, FPS):
        counts["STATIC"] += 1
        samples.setdefault("STATIC", (second, difference))
    return shot.id, counts, samples, checked, sample


def make_sheet(chapter, panels):
    w, h, gutter, stride = 520, 292, 10, 324
    sheet = Image.new("RGB", (1600, math.ceil(len(panels) / 3) * stride + gutter), "#212129")
    labels = ImageDraw.Draw(sheet)
    for index, (shot_id, panel) in enumerate(panels):
        x = gutter + (index % 3) * (w + gutter)
        y = gutter + (index // 3) * stride
        sheet.paste(panel, (x, y))
        labels.text((x + 5, y + h + 4), shot_id, fill="white")
    sheet.save(OUT / f"{chapter}_sheet.jpg", quality=94)


def qa(chapters, workers, every_frame):
    from msh_a import __name__ as shot_module
    import sys

    import msh_b
    import msh_c

    Q.watch(sys.modules[shot_module], msh_b, msh_c, heights=Cast.HT)
    shots = registry().shots
    with get_context("fork").Pool(workers) as pool:
        for chapter in chapters:
            selected = [shot for shot in shots if shot.line["ch"] == chapter]
            results = pool.starmap(inspect_shot, [(shot, every_frame) for shot in selected])
            counts, panels, checked = Counter(), [], 0
            for shot_id, hits, samples, frames, panel in results:
                counts.update(hits)
                checked += frames
                panels.append((shot_id, panel))
                if hits:
                    print(shot_id, dict(hits), samples, flush=True)
            make_sheet(chapter, panels)
            print(chapter, len(panels), "shots", checked, "frames", dict(counts), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["qa", "sheets"])
    parser.add_argument("chapters", nargs="*", default=["c01", "c02", "c03", "c04"])
    parser.add_argument("--workers", type=int, default=3)
    args = parser.parse_args()
    qa(args.chapters, args.workers, args.mode == "qa")
