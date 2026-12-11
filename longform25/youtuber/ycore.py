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

import ycast as Cast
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

    def cut(self, lid, beats, *, min_seconds=2, cues=None):
        """Divide the line among its authored beats, including the following pause."""
        line = self.lines[lid]
        following = self.line_order[self.line_order.index(lid) + 1:]
        stop = round((self.lines[following[0]]["t0"] if following else self.total) * FPS)
        start = round(line["t0"] * FPS) if self.shots else 0
        count = max(math.ceil((stop - start) / (5 * FPS)), min(len(beats), (stop - start) // round(min_seconds * FPS)))
        boundaries = None
        if cues is not None:
            words = line["words"]
            cursor = 0
            boundaries = [start]
            for phrase, fallback, *offset in cues:
                phrase = phrase.split() if phrase else None
                tokens = [word.lower().strip(".,!?…") for _, _, word in words]
                match = next((i for i in range(cursor, len(tokens))
                              if phrase and tokens[i:i+len(phrase)] == phrase), None)
                target = start + round((stop-start)*fallback)
                if match is not None:
                    target = math.ceil((words[match][0] + (offset[0] if offset else 0))*FPS)
                    cursor = match if offset and offset[0] < 0 else match + len(phrase)
                boundaries.append(min(stop-1, max(boundaries[-1]+1, target)))
            boundaries.append(stop)
            count = len(beats)
            if self.real:
                minimums = [36 if line["who"] and not beat[-1] else 48 for beat in beats]
                if sum(minimums) > stop - start:
                    raise ValueError(f"Not enough time for the authored cuts in {lid}")
                for index in range(1, count):
                    earliest = boundaries[index - 1] + minimums[index - 1]
                    latest = stop - sum(minimums[index:])
                    boundaries[index] = min(latest, max(earliest, boundaries[index]))
            if len(boundaries) != count+1:
                raise ValueError(f"Cue count for {lid}")
        if count != len(beats) and not (line["who"] and len(beats) == 1):
            beats = tuple(beats[min(i, len(beats) - 1)] for i in range(count))
        count = len(beats)
        for index, (stage, camera, size, action, dialogue) in enumerate(beats):
            a = start + round((stop - start) * index / count)
            b = start + round((stop - start) * (index + 1) / count)
            if boundaries is not None:
                a,b = boundaries[index:index+2]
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
    from ysh_a import register
    from ysh_b import register as register_middle

    from ysh_c import register as register_finale

    result = Registry(json.loads((OUT / "global.json").read_text()))
    register(result)
    register_middle(result)
    register_finale(result)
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
    import ysh_a
    import ysh_b
    import ysh_c

    shot = shot or registry().at(frame)
    module = next(m for m in (ysh_a, ysh_b, ysh_c) if shot.stage in m.STAGES)
    u = (frame - shot.start) / FPS
    t = frame / FPS
    cx, cy, zoom = shot.camera
    camera = CM.push(CM.cam(cx, cy, zoom), u, shot.duration, .034)
    camera["cx"] += 47 * shot.drift * u / zoom
    if shot.stage == "track":
        camera["cx"] += ysh_b.race_pan(shot,u)
    if shot.stage == "maze" or shot.action == "pov":
        camera = CM.handheld(camera, u, 10)
    if shot.action == "tilt":
        progress = min(1, u / max(.1, shot.duration))
        camera["cy"] += (138 * progress - 50 if shot.line["ch"] == "c01" else 305 * progress - 135)
    if shot.line["ch"] == "c01" and shot.action == "crane":
        p = I.clamp(u / shot.duration)
        # Start high on the scoreboard, travel down and across the maze,
        # then settle on the deck as the scaffold enters the foreground.
        camera.update(cx=1250-133*p+110*math.sin(math.pi*p),
                      cy=310+318*p+358*math.sin(math.pi*p)**2,
                      z=1.85-.11*p-.95*math.sin(math.pi*p),rot=0)
    elif shot.action in {"rise", "crane"}:
        camera["cy"] -= (565 if shot.action == "rise" else 115) * u / shot.duration
    if shot.action=="match":
        f=I.clamp(u/shot.duration)
        ease=f*f*(3-2*f)
        camera.update(cx=920+70*ease, cy=699+62*ease,
                      z=6.76-4.31*(.30*f+.70*ease))
    camera = CM.clamp_cam(camera)
    rigs = {}
    # Cairo device scale retains full-resolution coordinates for autoqa and bubbles.
    scale = .25 if qa_preview else 1
    surface = I.surf(round(W * scale), round(H * scale))
    surface.set_device_scale(scale, scale)
    c = cairo.Context(surface)
    c.save()
    CM.apply(c, CM.clamp_cam(camera))
    stage = "beds_awake" if shot.stage == "beds" and shot.action in {"announce", "prize", "crowd"} else shot.stage
    if shot.stage=="night_script" and shot.action in {"cover","crawl"}:
        stage="night_script_cover"
    c.set_source_surface(module.background(stage))
    c.paint()
    if motion:
        import motionqa
        motionqa.begin(c)
    module.play(c, shot, u, t, rigs)
    c.restore()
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
            side = 1 if px <= W * .52 and shot.stage != "ward" else -1
            bx = I.clamp(px + side * (abs(rx - px) + 385), 345, W - 345)
            offset = 125 if shot.action == "genius" else 250
            by = I.clamp(py - offset, 145, H - 145)
            I.bubble(c, line["text"], visible, bx, by,
                     (px + side * abs(rx - px) * .82, py + 14),
                     (t - max(line["t0"], shot.start / FPS)) * FPS, 40, 520)
    return I.to_pil(surface).convert("RGB")


def inspect_shot(shot, every_frame):
    counts, samples, checked = Counter(), {}, 0
    middle = (shot.start + shot.stop) // 2
    end_of_line = math.floor(shot.line["t1"] * FPS) - 1
    if shot.dialogue and shot.start <= end_of_line < shot.stop:
        middle = end_of_line
    frames = []
    sample = None
    for frame in range(shot.start, shot.stop) if every_frame else [middle]:
        Q.begin(shot.id, wide=shot.size == "wide")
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
    import ysh_a
    import ysh_b
    import ysh_c

    for module in (ysh_a, ysh_b, ysh_c):
        for stage in module.STAGES:
            module.background(stage)
    Q.watch(I, heights=Cast.HEIGHT)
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
