"""Shot registry and 1920×1080 frame renderer shared by every film (generalised from hidden/hdcore.py).

The film's shots module provides:
    register(r)                      r.cut(line_id, beats, cues=..., min_seconds=...) for every line
    play(c, shot, u, t, rigs)        draw people/props; fill rigs[name] = {"head": (x, y, r), ...}
    overlay(c, shot, u, t, camera)   screen-space drawing after the camera (optional)
    move(camera, shot, u)            camera tweaks (optional)
    LANG {line_id: tag}, lang_tag(c, tag, bx, by)   (optional)
The sets module provides bake(stage) -> PIL image of the world (2400×1350).
New shot code imports `from filmkit.core import registry, speaking, FPS`.
"""
from bisect import bisect_right
from dataclasses import dataclass, replace
from functools import lru_cache
import json
import math

import cairo

from . import film as _film

W, H = 1920, 1080


def __getattr__(name):                 # FPS / OUT follow the loaded film
    if name == "FPS":
        return _film.current().fps
    if name == "OUT":
        return _film.current().out
    raise AttributeError(name)


def _fps():
    return _film.current().fps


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
        return (self.stop - self.start) / _fps()


class Registry:
    def __init__(self, timeline):
        self.lines = {line["id"]: line for line in timeline["lines"]}
        self.line_order = list(self.lines)
        self.total = timeline["total"]
        self.real = timeline["mode"] == "real"
        self.shots = []
        self.starts = []

    def cut(self, lid, beats, *, min_seconds=2, cues=None):
        """Divide the line among its authored beats, including the following pause.
        cues: [(phrase, fallback_fraction[, offset_s]), ...] — one per cut after the first."""
        FPS = _fps()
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
                a, b = boundaries[index:index+2]
            if self.shots and a != self.shots[-1].stop:
                raise ValueError(f"Gap or overlap before {lid}")
            self.starts.append(a)
            self.shots.append(Shot(f"{lid}_{index + 1:02}", line, a, b, stage,
                                   camera, size, action, (-1) ** index, dialogue))

    def lock_picture(self):
        """Meet cut minimums while holding spoken dialogue on its speaker."""
        FPS = _fps()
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
        self.shots = [replace(s, start=a, stop=b) for s, a, b in zip(cuts, bounds, bounds[1:])]

    def at(self, frame):
        index = bisect_right(self.starts, frame) - 1
        if index < 0 or frame >= self.shots[-1].stop:
            raise IndexError(frame)
        return self.shots[index]


def modules():
    """(cast, sets, shots) film modules, imported in this order (cast first: it may set up sys.path)."""
    f = _film.current()
    return f.module("cast"), f.module("sets"), f.module("shots")


@lru_cache(maxsize=1)
def registry():
    _, _, shots = modules()
    result = Registry(json.loads((_film.current().out / "global.json").read_text()))
    shots.register(result)
    if result.real:
        result.lock_picture()
    return result


@lru_cache(maxsize=1)
def envelopes():
    path = _film.current().out / "env.json"
    return json.loads(path.read_text()) if path.exists() else {}


def speaking(shot, t):
    """Mouth opening 0..1 for the shot's speaker at time t (VO envelope, else a fake flap)."""
    import ifnlib as I
    line = shot.line
    if not line["who"] or not line["t0"] <= t < line["t1"]:
        return 0
    index = int((t - line["t0"]) * _fps())
    envelope = envelopes().get(line["id"])
    if envelope is not None:
        return I.clamp((envelope[min(index, len(envelope) - 1)] - .1) * 1.6)
    return .18 + .65 * abs(math.sin(index * .64))


@lru_cache(maxsize=36)
def background(stage, size, zoom):
    from PIL import ImageFilter
    import camera as CM
    _, S, _ = modules()
    image = S.bake(stage)
    blur = CM.depth_blur(size) / zoom
    if blur > .3:
        image = image.filter(ImageFilter.GaussianBlur(blur))
    data = bytearray(image.tobytes("raw", "BGRX"))
    return cairo.ImageSurface.create_for_data(data, cairo.FORMAT_RGB24, image.width, image.height)


def _aligned_visible(line, t):
    word_count = len(line["text"].split())
    # The aligner sometimes emits a second transcript after the spoken line: use the first occurrence of each
    # consecutive script word.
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
    return visible, word_count


def render_frame(frame, shot=None, *, qa_preview=False):
    """One frame as a PIL RGB image (qa_preview: quarter size, same 1920×1080 geometry for QA hooks)."""
    import camera as CM
    import ifnlib as I
    _, _, shots = modules()
    FPS = _fps()
    shot = shot or registry().at(frame)
    u = (frame - shot.start) / FPS
    t = frame / FPS
    cx, cy, zoom = shot.camera
    camera = CM.push(CM.cam(cx, cy, zoom), u, shot.duration, .03)
    camera["cx"] += 60 * shot.drift * u / zoom
    move = getattr(shots, "move", None)
    if move:
        camera = move(camera, shot, u)
    camera = CM.clamp_cam(camera)
    rigs = {}
    scale = .25 if qa_preview else 1
    surface = I.surf(round(W * scale), round(H * scale))
    surface.set_device_scale(scale, scale)
    c = cairo.Context(surface)
    c.save()
    CM.apply(c, camera)
    c.set_source_surface(background(shot.stage, shot.size, zoom))
    c.paint()
    shots.play(c, shot, u, t, rigs)
    c.restore()
    over = getattr(shots, "overlay", None)
    if over:
        over(c, shot, u, t, camera)
    line = shot.line
    if shot.dialogue and line["who"] in rigs and line["t0"] <= t:
        visible, _ = _aligned_visible(line, t)
        if visible:
            hx, hy, radius = rigs[line["who"]]["head"]
            px, py = CM.world_to_screen(camera, hx, hy)
            rx, _ = CM.world_to_screen(camera, hx + radius, hy)
            rcfg = _film.current().cfg["render"]
            right, left = rcfg["bubble_right"], rcfg.get("bubble_left", [])
            side = -1 if shot.id in left else 1 if shot.id in right or px <= W * .5 else -1
            bx = I.clamp(px + side * (abs(rx - px) + 315), 310, W - 310)
            by = I.clamp(py - 200, 100, H - 110)
            I.bubble(c, line["text"], visible, bx, by,
                     (px + side * abs(rx - px) * .84, py + 12),
                     (t - max(line["t0"], shot.start / FPS)) * FPS, 40, 475)
            tag = getattr(shots, "LANG", {}).get(line["id"])
            if tag:
                shots.lang_tag(c, tag, bx, by)
    return I.to_pil(surface).convert("RGB")
