"""Register line-relative shots and render 1920×1080 frames at 30 fps."""
import argparse
from bisect import bisect_right
from collections import Counter
from dataclasses import dataclass, replace
from functools import lru_cache
import json
import math
from multiprocessing import get_context

import cairo
from PIL import Image, ImageDraw

import lcast as Cast
import autoqa as Q
import lsets as S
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
                minimum = min(round(min_seconds * FPS), (stop - start) // count)
                minimums = [minimum] * count
                if sum(minimums) > stop - start:
                    raise ValueError(f"Not enough time for the authored cuts in {lid}")
                for index in range(1, count):
                    earliest = max(boundaries[index - 1] + minimums[index - 1],
                                   stop - (count - index) * 5 * FPS)
                    latest = min(stop - sum(minimums[index:]),
                                 boundaries[index - 1] + 5 * FPS)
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

    def lock_picture(self):
        """Meet cut minimums while holding spoken dialogue on its speaker."""
        cuts = self.shots
        bounds = [s.start for s in cuts] + [cuts[-1].stop]
        min_frames = [36 if s.line["who"] and not s.dialogue else 48 for s in cuts]
        latest = [bounds[-1]] * len(bounds)
        for i in range(len(cuts) - 1, -1, -1):
            latest[i] = latest[i + 1] - min_frames[i]
            if cuts[i].dialogue:
                latest[i] = min(latest[i], round(cuts[i].line["t0"] * FPS))
        for i, shot in enumerate(cuts):
            earliest = bounds[i] + min_frames[i]
            if shot.dialogue:
                earliest = max(earliest, math.ceil((shot.line["t1"] - .05) * FPS))
            if earliest > latest[i + 1]:
                raise ValueError(f"Cannot protect dialogue timing around {shot.id}")
            bounds[i + 1] = max(earliest, min(bounds[i + 1], latest[i + 1]))
        self.starts = bounds[:-1]
        self.shots = [replace(s, start=a, stop=b)
                      for s, a, b in zip(cuts, bounds, bounds[1:])]


    def at(self, frame):
        index = bisect_right(self.starts, frame) - 1
        if index < 0 or frame >= self.shots[-1].stop:
            raise IndexError(frame)
        return self.shots[index]


@lru_cache(maxsize=1)
def registry():
    import lsh_a
    import lsh_b
    import lsh_c

    result = Registry(json.loads((OUT / "global.json").read_text()))
    lsh_a.register(result)
    lsh_b.register(result)
    lsh_c.register(result)
    if result.real:
        result.lock_picture()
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


@lru_cache(maxsize=36)
def background(stage, size, zoom):
    from PIL import ImageFilter
    import lsh_b
    import lsh_c

    with S.prop_drawing():
        if stage in lsh_b.SETS:
            image = lsh_b.bake(stage)
        elif stage in lsh_c.SETS:
            image = lsh_c.bake(stage)
        else:
            image = S.bake(stage)
    blur = CM.depth_blur(size) / zoom
    if blur > .3:
        image = image.filter(ImageFilter.GaussianBlur(blur))
    data = bytearray(image.tobytes("raw", "BGRX"))
    return cairo.ImageSurface.create_for_data(data, cairo.FORMAT_RGB24,
                                              image.width, image.height)


def render_frame(frame, shot=None, *, qa_preview=False):
    import lsh_a

    import lsh_b
    import lsh_c

    shot = shot or registry().at(frame)
    chapter = shot.line["ch"]
    shots = lsh_a if chapter < "c05" else lsh_b if chapter < "c10" else lsh_c
    stage = lsh_c.effective_stage(shot) if shots is lsh_c else shot.stage
    u = (frame - shot.start) / FPS
    t = frame / FPS
    cx, cy, zoom = shot.camera
    camera = CM.push(CM.cam(cx, cy, zoom), u, shot.duration, .03)
    camera["cx"] += 60 * shot.drift * u / zoom
    camera = shots.move(camera, shot, u)
    camera = CM.clamp_cam(camera)
    rigs = {}
    # Device scale leaves the QA geometry in 1920×1080 coordinates.
    scale = .25 if qa_preview else 1
    surface = I.surf(round(W * scale), round(H * scale))
    surface.set_device_scale(scale, scale)
    c = cairo.Context(surface)
    c.save()
    CM.apply(c, camera)
    c.set_source_surface(background(stage, shot.size, zoom))
    c.paint()
    with S.prop_drawing():
        shots.play(c, shot, u, t, rigs)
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
            side = 1 if px <= W * .5 else -1
            bx = I.clamp(px + side * (abs(rx - px) + 315), 310, W - 310)
            by = I.clamp(py - 200, 100, H - 110)
            I.bubble(c, line["text"], visible, bx, by,
                     (px + side * abs(rx - px) * .84, py + 12),
                     (t - max(line["t0"], shot.start / FPS)) * FPS, 40, 475)
    return I.to_pil(surface).convert("RGB")


def inspect_shot(shot, every_frame):
    counts, samples, checked = Counter(), {}, 0
    middle = (shot.start + shot.stop) // 2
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
    for second, difference in Q.static_check(frames, FPS) if len(frames) >= FPS else []:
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
    import lsh_a

    shots = registry().shots
    import lsh_b
    import lsh_c

    Q.watch(I, lsh_a, lsh_b, lsh_c, heights=Cast.HEIGHT)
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
