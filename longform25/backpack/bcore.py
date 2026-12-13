"""Register line-relative shots and render 1920×1080 frames at 30 fps."""
from bisect import bisect_right
from dataclasses import dataclass
from functools import lru_cache
import json
import math

import cairo
from PIL import Image, ImageDraw

import bcast as Cast
import autoqa as Q
import camera as CM
import ifnlib as I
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
        self.real = timeline["mode"] == "real"
        self.shots = []
        self.starts = []

    def cut(self, lid, beats):
        """Fit authored scene changes to narration without losing a short line."""
        line = self.lines[lid]
        index = self.line_order.index(lid)
        following = self.line_order[index + 1:]
        start = 0 if index == 0 else round(line["t0"] * FPS)
        stop = round((self.lines[following[0]]["t0"] if following else self.total) * FPS)
        count = max(len(beats), math.ceil((stop - start) / (5 * FPS)))
        # On faster real readings, retain all distinct actions even if a cut
        # needs to be shorter than the target cadence.
        for i in range(count):
            beat = beats[min(len(beats) - 1, i * len(beats) // count)]
            stage, camera, size, action, dialogue = beat
            a = start + round((stop - start) * i / count)
            b = start + round((stop - start) * (i + 1) / count)
            if self.shots and a != self.shots[-1].stop:
                raise ValueError(f"Gap or overlap before {lid}")
            self.starts.append(a)
            self.shots.append(Shot(f"{lid}_{i + 1:02}", line, a, b, stage,
                                   camera, size, action, (-1) ** i, dialogue))

    def at(self, frame):
        index = bisect_right(self.starts, frame) - 1
        if index < 0 or frame >= self.shots[-1].stop:
            raise IndexError(frame)
        return self.shots[index]


@lru_cache(maxsize=1)
def registry():
    from bsh_a import register
    from bsh_b import register as register_hybrid

    result = Registry(json.loads((OUT / "global.json").read_text()))
    register_hybrid(result, opening=True)
    register(result)
    register_hybrid(result, opening=False)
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


def render_frame(frame, shot=None, *, qa_preview=False, motion=False):
    import bsh_a

    shot = shot or registry().at(frame)
    u = (frame - shot.start) / FPS
    t = frame / FPS
    if shot.line["ch"] in {"c01", "c02", "c09", "c10", "c11", "c12", "c13"}:
        from bsh_b import render
        return render(frame, shot, u, t, qa_preview, motion)
    camera = bsh_a.camera_for(shot, u)
    rigs = {}
    # Cairo device scale retains full-resolution coordinates for autoqa and bubbles.
    scale = .25 if qa_preview else 1
    surface = I.surf(round(W * scale), round(H * scale))
    surface.set_device_scale(scale, scale)
    c = cairo.Context(surface)
    c.save()
    CM.apply(c, CM.clamp_cam(camera))
    c.set_source_surface(bsh_a.background(shot.stage))
    c.paint()
    if motion:
        import motionqa
        motionqa.begin(c)
    bsh_a.play(c, shot, u, t, rigs)
    c.restore()
    dialogue(c, shot, t, rigs, camera)
    return I.to_pil(surface).convert("RGB")


def dialogue(c, shot, t, rigs, camera, placement=None):
    line = shot.line
    if shot.dialogue and line["who"] in rigs and line["t0"] <= t:
        word_count = len(line["text"].split())
        # The aligner sometimes emits a second transcript after the spoken line.
        # Use the first occurrence of each consecutive script word.
        aligned = []
        script = [word.casefold().strip(".,!?…") for word in line["text"].split()]
        for start, end, word in line["words"]:
            if len(aligned) == word_count:
                break
            if word.casefold().strip(".,!?…") == script[len(aligned)]:
                aligned.append(start)
        if len(aligned) == word_count:
            visible = sum(start <= t + .10 for start in aligned)
        else:
            spoken = sum(start <= t + .06 for start, _, _ in line["words"])
            visible = math.ceil(spoken / max(1, len(line["words"])) * word_count)
        if t >= line["t1"] - .25:
            visible = word_count
        if visible:
            hx, hy, radius = rigs[line["who"]]["head"]
            px, py = CM.world_to_screen(camera, hx, hy)
            rx, _ = CM.world_to_screen(camera, hx + radius, hy)
            if shot.action in {"normal","ask","speech","frame"}:
                side = 1
            elif shot.action == "yes":
                side = -1
            else:
                side = -1 if px > W * .52 else 1
            bx = I.clamp(px + side * (abs(rx - px) + 385), 345, W - 345)
            offset = 165 if shot.action == "announce" else 285
            by = I.clamp(py - offset, 145, H - 145)
            if placement is not None:
                bx, by = placement
            I.bubble(c, line["text"], visible, bx, by,
                     (px + side * abs(rx - px) * .82, py + 14),
                     (t - max(line["t0"], shot.start / FPS)) * FPS, 40, 520)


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


